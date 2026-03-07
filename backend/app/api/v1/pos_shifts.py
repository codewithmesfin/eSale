from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import List
from datetime import datetime

from app.db.session import get_db
from app.db.models.pos import POSShift, POSShiftTransaction, POSTerminal
from app.db.models.user import User
from app.schemas.pos import (
    POSShiftOpen, POSShiftClose, POSShiftResponse,
    POSShiftTransactionCreate, POSShiftTransactionResponse
)
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/open', response_model=POSShiftResponse)
async def open_shift(
    payload: POSShiftOpen,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Open a new POS shift"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    # Verify terminal exists
    stmt = select(POSTerminal).where(POSTerminal.id == payload.pos_terminal_id)
    res = await db.execute(stmt)
    terminal = res.scalar_one_or_none()
    if not terminal:
        raise HTTPException(status_code=404, detail="POS Terminal not found")
    
    # Check if there's an open shift for this terminal
    stmt = select(POSShift).where(
        POSShift.pos_terminal_id == payload.pos_terminal_id,
        POSShift.status == 'open'
    )
    res = await db.execute(stmt)
    existing_shift = res.scalar_one_or_none()
    if existing_shift:
        raise HTTPException(status_code=400, detail="A shift is already open for this terminal")
    
    shift = POSShift(
        id=uuid4(),
        tenant_id=tenant_id,
        pos_terminal_id=payload.pos_terminal_id,
        opened_by=current_user.id,
        opening_cash=payload.opening_cash,
        status='open'
    )
    db.add(shift)
    await db.commit()
    await db.refresh(shift)
    return shift


@router.post('/{shift_id}/close', response_model=POSShiftResponse)
async def close_shift(
    shift_id: uuid4,
    payload: POSShiftClose,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Close a POS shift"""
    stmt = select(POSShift).where(POSShift.id == shift_id)
    res = await db.execute(stmt)
    shift = res.scalar_one_or_none()
    if not shift:
        raise HTTPException(status_code=404, detail="Shift not found")
    
    if shift.status == 'closed':
        raise HTTPException(status_code=400, detail="Shift is already closed")
    
    shift.closed_by = current_user.id
    shift.closed_at = datetime.utcnow()
    shift.actual_cash = payload.actual_cash
    shift.notes = payload.notes
    shift.status = 'closed'
    
    await db.commit()
    await db.refresh(shift)
    return shift


@router.get('/', response_model=List[POSShiftResponse])
async def list_shifts(
    skip: int = 0,
    limit: int = 100,
    terminal_id: uuid4 = None,
    status: str = None,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List POS shifts"""
    stmt = select(POSShift)
    
    if terminal_id:
        stmt = stmt.where(POSShift.pos_terminal_id == terminal_id)
    if status:
        stmt = stmt.where(POSShift.status == status)
    
    stmt = stmt.offset(skip).limit(limit).order_by(POSShift.opened_at.desc())
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{shift_id}', response_model=POSShiftResponse)
async def get_shift(
    shift_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific shift"""
    stmt = select(POSShift).where(POSShift.id == shift_id)
    res = await db.execute(stmt)
    shift = res.scalar_one_or_none()
    if not shift:
        raise HTTPException(status_code=404, detail="Shift not found")
    return shift


@router.get('/{shift_id}/transactions', response_model=List[POSShiftTransactionResponse])
async def list_shift_transactions(
    shift_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List transactions for a specific shift"""
    stmt = select(POSShiftTransaction).where(POSShiftTransaction.shift_id == shift_id)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.post('/transactions', response_model=POSShiftTransactionResponse)
async def create_shift_transaction(
    payload: POSShiftTransactionCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a shift transaction (sale, refund, cash in/out)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    # Verify shift exists and is open
    stmt = select(POSShift).where(POSShift.id == payload.shift_id)
    res = await db.execute(stmt)
    shift = res.scalar_one_or_none()
    if not shift:
        raise HTTPException(status_code=404, detail="Shift not found")
    if shift.status != 'open':
        raise HTTPException(status_code=400, detail="Shift is not open")
    
    transaction = POSShiftTransaction(
        id=uuid4(),
        shift_id=payload.shift_id,
        invoice_id=payload.invoice_id,
        payment_id=payload.payment_id,
        transaction_type=payload.transaction_type,
        amount=payload.amount,
        reference_number=payload.reference_number
    )
    db.add(transaction)
    
    # Update expected cash based on transaction type
    if payload.transaction_type in ['sale', 'cash_in']:
        shift.expected_cash += payload.amount
    elif payload.transaction_type in ['refund', 'cash_out']:
        shift.expected_cash -= payload.amount
    
    await db.commit()
    await db.refresh(transaction)
    return transaction
