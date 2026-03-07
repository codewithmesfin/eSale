from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from decimal import Decimal
from typing import List
import hashlib, json

from app.db.session import get_db
from app.db.models.invoice import Invoice, InvoiceItem
from app.db.models.item import Item
from app.db.models.user import User
from app.schemas.invoice import InvoiceCreate, InvoiceRead
from app.services.idempotency import ensure_idempotency
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=InvoiceRead)
async def create_invoice(
    payload: InvoiceCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
    idempotency_key: str | None = Header(default=None, alias='X-Idempotency-Key')
):
    """Create a new invoice (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    if idempotency_key:
        req_hash = hashlib.sha256(json.dumps(payload.model_dump(), sort_keys=True, default=str).encode()).hexdigest()
        await ensure_idempotency(db, tenant_id=tenant_id, key=idempotency_key, request_hash=req_hash)
    
    inv = Invoice(
        id=uuid4(),
        tenant_id=tenant_id,
        invoice_number=f"INV-{uuid4().hex[:8]}",
        customer_id=payload.customer_id,
        status='draft',
        currency=payload.currency,
        created_by=current_user.id if hasattr(current_user, 'id') else None
    )
    db.add(inv)
    subtotal = Decimal('0')
    tax_total = Decimal('0')
    line_no = 1
    for it in payload.items:
        item = await db.get(Item, it.item_id)
        line_total = (it.unit_price * it.quantity) - (it.discount or Decimal('0'))
        subtotal += line_total
        tax_amount = line_total * Decimal('0.15')  # Default 15% VAT
        tax_total += tax_amount
        db.add(InvoiceItem(
            id=uuid4(),
            tenant_id=tenant_id,
            invoice_id=inv.id,
            line_number=line_no,
            item_id=it.item_id,
            quantity=it.quantity,
            unit_price=it.unit_price,
            discount=it.discount or Decimal('0'),
            total_line_amount=line_total,
            tax_amount=tax_amount
        ))
        line_no += 1
    
    inv.subtotal = subtotal
    inv.tax_total = tax_total
    inv.grand_total = subtotal + tax_total
    await db.commit()
    await db.refresh(inv)
    return inv


@router.get('/', response_model=List[InvoiceRead])
async def list_invoices(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all invoices (READ LIST)"""
    stmt = select(Invoice).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{invoice_id}', response_model=InvoiceRead)
async def get_invoice(
    invoice_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific invoice by ID (READ ONE)"""
    stmt = select(Invoice).where(Invoice.id == invoice_id)
    res = await db.execute(stmt)
    inv = res.scalar_one_or_none()
    if not inv:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return inv


@router.put('/{invoice_id}', response_model=InvoiceRead)
async def update_invoice(
    invoice_id: uuid4,
    payload: InvoiceCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update an invoice (UPDATE)"""
    stmt = select(Invoice).where(Invoice.id == invoice_id)
    res = await db.execute(stmt)
    inv = res.scalar_one_or_none()
    if not inv:
        raise HTTPException(status_code=404, detail="Invoice not found")
    
    if inv.status == 'cancelled':
        raise HTTPException(status_code=400, detail="Cannot update a cancelled invoice")
    
    inv.customer_id = payload.customer_id
    inv.currency = payload.currency
    
    await db.commit()
    await db.refresh(inv)
    return inv


@router.delete('/{invoice_id}')
async def delete_invoice(
    invoice_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete an invoice (DELETE)"""
    stmt = select(Invoice).where(Invoice.id == invoice_id)
    res = await db.execute(stmt)
    inv = res.scalar_one_or_none()
    if not inv:
        raise HTTPException(status_code=404, detail="Invoice not found")
    
    await db.delete(inv)
    await db.commit()
    return {"message": "Invoice deleted successfully"}
