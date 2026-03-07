from fastapi import APIRouter, Depends, HTTPException, Header
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from decimal import Decimal
from typing import List, Optional
import hashlib, json

from app.db.session import get_db
from app.db.models.payment import Payment
from app.db.models.user import User
from app.schemas.payment import PaymentCreate, PaymentRead
from app.services.idempotency import ensure_idempotency
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=PaymentRead)
async def create_payment(
    payload: PaymentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),
    idempotency_key: str | None = Header(default=None, alias='X-Idempotency-Key')
):
    """Create a new payment (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    if idempotency_key:
        req_hash = hashlib.sha256(json.dumps(payload.model_dump(), sort_keys=True, default=str).encode()).hexdigest()
        await ensure_idempotency(db, tenant_id=tenant_id, key=idempotency_key, request_hash=req_hash)
    
    p = Payment(
        id=uuid4(),
        tenant_id=tenant_id,
        customer_id=payload.customer_id,
        amount=payload.amount,
        currency=payload.currency,
        created_by=current_user.id if hasattr(current_user, 'id') else None
    )
    db.add(p)
    await db.commit()
    await db.refresh(p)
    return p


@router.get('/', response_model=List[PaymentRead])
async def list_payments(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all payments (READ LIST)"""
    stmt = select(Payment).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{payment_id}', response_model=PaymentRead)
async def get_payment(
    payment_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific payment by ID (READ ONE)"""
    stmt = select(Payment).where(Payment.id == payment_id)
    res = await db.execute(stmt)
    p = res.scalar_one_or_none()
    if not p:
        raise HTTPException(status_code=404, detail="Payment not found")
    return p


@router.put('/{payment_id}', response_model=PaymentRead)
async def update_payment(
    payment_id: uuid4,
    payload: PaymentCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a payment (UPDATE)"""
    stmt = select(Payment).where(Payment.id == payment_id)
    res = await db.execute(stmt)
    p = res.scalar_one_or_none()
    if not p:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    p.customer_id = payload.customer_id
    p.amount = payload.amount
    p.currency = payload.currency
    
    await db.commit()
    await db.refresh(p)
    return p


@router.delete('/{payment_id}')
async def delete_payment(
    payment_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a payment (DELETE)"""
    stmt = select(Payment).where(Payment.id == payment_id)
    res = await db.execute(stmt)
    p = res.scalar_one_or_none()
    if not p:
        raise HTTPException(status_code=404, detail="Payment not found")
    
    await db.delete(p)
    await db.commit()
    return {"message": "Payment deleted successfully"}
