from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func, and_
from uuid import uuid4
from typing import Optional
from datetime import datetime, date
from decimal import Decimal
from pydantic import BaseModel

from app.db.session import get_db
from app.db.models.pos import POSShift, POSShiftTransaction, POSTerminal
from app.db.models.invoice import Invoice, InvoiceItem
from app.db.models.payment import Payment, InvoicePayment
from app.db.models.inventory import InventoryLedger
from app.db.models.user import User
from app.api.deps import get_current_user

router = APIRouter()


# Response schemas for reports
class XReportData(BaseModel):
    shift_id: str
    terminal_name: str
    opened_at: datetime
    opened_by: str
    opening_cash: Decimal
    expected_cash: Decimal
    total_sales: Decimal
    total_refunds: Decimal
    total_cash_in: Decimal
    total_cash_out: Decimal
    transaction_count: int


class ZReportData(BaseModel):
    shift_id: str
    terminal_name: str
    opened_at: datetime
    closed_at: datetime
    opened_by: str
    closed_by: str
    opening_cash: Decimal
    expected_cash: Decimal
    actual_cash: Decimal
    variance: Decimal
    total_sales: Decimal
    total_refunds: Decimal
    total_cash_in: Decimal
    total_cash_out: Decimal
    transaction_count: int
    invoice_count: int


class DailySalesData(BaseModel):
    date: date
    total_sales: Decimal
    total_tax: Decimal
    total_discount: Decimal
    invoice_count: int


class InventoryBalanceData(BaseModel):
    item_id: str
    item_name: str
    warehouse_id: str
    warehouse_name: str
    total_in: Decimal
    total_out: Decimal
    balance: Decimal


@router.get('/x-report/{shift_id}')
async def get_x_report(
    shift_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get X-Report: Current shift summary (without closing)"""
    stmt = select(POSShift).where(POSShift.id == shift_id)
    res = await db.execute(stmt)
    shift = res.scalar_one_or_none()
    if not shift:
        raise HTTPException(status_code=404, detail="Shift not found")
    
    # Get terminal info
    stmt = select(POSTerminal).where(POSTerminal.id == shift.pos_terminal_id)
    res = await db.execute(stmt)
    terminal = res.scalar_one_or_none()
    
    # Get transactions for the shift
    stmt = select(POSShiftTransaction).where(POSShiftTransaction.shift_id == shift_id)
    res = await db.execute(stmt)
    transactions = list(res.scalars().all())
    
    # Calculate totals
    total_sales = Decimal('0')
    total_refunds = Decimal('0')
    total_cash_in = Decimal('0')
    total_cash_out = Decimal('0')
    
    for txn in transactions:
        if txn.transaction_type == 'sale':
            total_sales += txn.amount
        elif txn.transaction_type == 'refund':
            total_refunds += txn.amount
        elif txn.transaction_type == 'cash_in':
            total_cash_in += txn.amount
        elif txn.transaction_type == 'cash_out':
            total_cash_out += txn.amount
    
    return XReportData(
        shift_id=str(shift_id),
        terminal_name=terminal.name if terminal else 'Unknown',
        opened_at=shift.opened_at,
        opened_by=str(shift.opened_by) if shift.opened_by else 'Unknown',
        opening_cash=shift.opening_cash,
        expected_cash=shift.expected_cash,
        total_sales=total_sales,
        total_refunds=total_refunds,
        total_cash_in=total_cash_in,
        total_cash_out=total_cash_out,
        transaction_count=len(transactions)
    )


@router.get('/z-report/{shift_id}')
async def get_z_report(
    shift_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get Z-Report: End of day shift closure summary"""
    stmt = select(POSShift).where(POSShift.id == shift_id)
    res = await db.execute(stmt)
    shift = res.scalar_one_or_none()
    if not shift:
        raise HTTPException(status_code=404, detail="Shift not found")
    
    if shift.status != 'closed':
        raise HTTPException(status_code=400, detail="Shift must be closed first to generate Z-Report")
    
    # Get terminal info
    stmt = select(POSTerminal).where(POSTerminal.id == shift.pos_terminal_id)
    res = await db.execute(stmt)
    terminal = res.scalar_one_or_none()
    
    # Get transactions
    stmt = select(POSShiftTransaction).where(POSShiftTransaction.shift_id == shift_id)
    res = await db.execute(stmt)
    transactions = list(res.scalars().all())
    
    # Get invoices for this shift
    stmt = select(Invoice).join(POSShiftTransaction, POSShiftTransaction.invoice_id == Invoice.id).where(
        POSShiftTransaction.shift_id == shift_id
    )
    res = await db.execute(stmt)
    invoices = list(res.scalars().all())
    
    # Calculate totals
    total_sales = Decimal('0')
    total_refunds = Decimal('0')
    total_cash_in = Decimal('0')
    total_cash_out = Decimal('0')
    
    for txn in transactions:
        if txn.transaction_type == 'sale':
            total_sales += txn.amount
        elif txn.transaction_type == 'refund':
            total_refunds += txn.amount
        elif txn.transaction_type == 'cash_in':
            total_cash_in += txn.amount
        elif txn.transaction_type == 'cash_out':
            total_cash_out += txn.amount
    
    variance = shift.actual_cash - shift.expected_cash
    
    return ZReportData(
        shift_id=str(shift_id),
        terminal_name=terminal.name if terminal else 'Unknown',
        opened_at=shift.opened_at,
        closed_at=shift.closed_at,
        opened_by=str(shift.opened_by) if shift.opened_by else 'Unknown',
        closed_by=str(shift.closed_by) if shift.closed_by else 'Unknown',
        opening_cash=shift.opening_cash,
        expected_cash=shift.expected_cash,
        actual_cash=shift.actual_cash,
        variance=variance,
        total_sales=total_sales,
        total_refunds=total_refunds,
        total_cash_in=total_cash_in,
        total_cash_out=total_cash_out,
        transaction_count=len(transactions),
        invoice_count=len(invoices)
    )


@router.get('/daily-sales')
async def get_daily_sales(
    start_date: date = None,
    end_date: date = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get daily sales report"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    stmt = select(
        func.date(Invoice.issue_date).label('date'),
        func.sum(Invoice.grand_total).label('total_sales'),
        func.sum(Invoice.tax_total).label('total_tax'),
        func.sum(Invoice.discount_total).label('total_discount'),
        func.count(Invoice.id).label('invoice_count')
    )
    
    if tenant_id:
        stmt = stmt.where(Invoice.tenant_id == tenant_id)
    if start_date:
        stmt = stmt.where(func.date(Invoice.issue_date) >= start_date)
    if end_date:
        stmt = stmt.where(func.date(Invoice.issue_date) <= end_date)
    
    stmt = stmt.group_by(func.date(Invoice.issue_date)).order_by(func.date(Invoice.issue_date).desc())
    res = await db.execute(stmt)
    
    results = []
    for row in res.all():
        results.append(DailySalesData(
            date=row.date,
            total_sales=row.total_sales or Decimal('0'),
            total_tax=row.total_tax or Decimal('0'),
            total_discount=row.total_discount or Decimal('0'),
            invoice_count=row.invoice_count
        ))
    
    return results


@router.get('/inventory-balance')
async def get_inventory_balance(
    warehouse_id: uuid4 = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get inventory balance by item and warehouse"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    # Get inventory movements aggregated
    stmt = select(
        InventoryLedger.item_id,
        InventoryLedger.warehouse_id,
        func.coalesce(func.sum(InventoryLedger.quantity_in), 0).label('total_in'),
        func.coalesce(func.sum(InventoryLedger.quantity_out), 0).label('total_out')
    )
    
    if tenant_id:
        stmt = stmt.where(InventoryLedger.tenant_id == tenant_id)
    if warehouse_id:
        stmt = stmt.where(InventoryLedger.warehouse_id == warehouse_id)
    
    stmt = stmt.group_by(InventoryLedger.item_id, InventoryLedger.warehouse_id)
    res = await db.execute(stmt)
    
    results = []
    for row in res.all():
        balance = (row.total_in or Decimal('0')) - (row.total_out or Decimal('0'))
        results.append(InventoryBalanceData(
            item_id=str(row.item_id),
            item_name='Item',  # Could join with Item model for name
            warehouse_id=str(row.warehouse_id) if row.warehouse_id else '',
            warehouse_name='Warehouse',  # Could join with Warehouse model for name
            total_in=row.total_in or Decimal('0'),
            total_out=row.total_out or Decimal('0'),
            balance=balance
        ))
    
    return results
