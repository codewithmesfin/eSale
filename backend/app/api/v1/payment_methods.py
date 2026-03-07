from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from pydantic import BaseModel
from typing import Optional, List

from app.db.session import get_db
from app.db.models.payment import PaymentMethod
from app.db.models.user import User
from app.api.deps import get_current_user

router = APIRouter()


class PaymentMethodCreate(BaseModel):
    name: str
    type: str = 'cash'
    provider: Optional[str] = None
    account_number: Optional[str] = None


class PaymentMethodUpdate(BaseModel):
    name: Optional[str] = None
    type: Optional[str] = None
    provider: Optional[str] = None
    account_number: Optional[str] = None
    is_active: Optional[bool] = None


class PaymentMethodResponse(BaseModel):
    id: str
    name: str
    type: str
    provider: Optional[str] = None
    account_number: Optional[str] = None
    is_active: bool = True

    class Config:
        from_attributes = True


@router.post('/', response_model=PaymentMethodResponse)
async def create_payment_method(
    payload: PaymentMethodCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new payment method (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    m = PaymentMethod(
        id=uuid4(),
        tenant_id=tenant_id,
        name=payload.name,
        type=payload.type,
        provider=payload.provider,
        account_number=payload.account_number
    )
    db.add(m)
    await db.commit()
    await db.refresh(m)
    return PaymentMethodResponse(
        id=str(m.id),
        name=m.name,
        type=m.type,
        provider=m.provider,
        account_number=m.account_number,
        is_active=m.is_active
    )


@router.get('/', response_model=List[PaymentMethodResponse])
async def list_payment_methods(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all payment methods (READ LIST)"""
    stmt = select(PaymentMethod).offset(skip).limit(limit)
    res = await db.execute(stmt)
    methods = res.scalars().all()
    return [
        PaymentMethodResponse(
            id=str(m.id),
            name=m.name,
            type=m.type,
            provider=m.provider,
            account_number=m.account_number,
            is_active=m.is_active
        )
        for m in methods
    ]


@router.get('/{payment_method_id}', response_model=PaymentMethodResponse)
async def get_payment_method(
    payment_method_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific payment method by ID (READ ONE)"""
    stmt = select(PaymentMethod).where(PaymentMethod.id == payment_method_id)
    res = await db.execute(stmt)
    m = res.scalar_one_or_none()
    if not m:
        raise HTTPException(status_code=404, detail="Payment method not found")
    return PaymentMethodResponse(
        id=str(m.id),
        name=m.name,
        type=m.type,
        provider=m.provider,
        account_number=m.account_number,
        is_active=m.is_active
    )


@router.put('/{payment_method_id}', response_model=PaymentMethodResponse)
async def update_payment_method(
    payment_method_id: uuid4,
    payload: PaymentMethodUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a payment method (UPDATE)"""
    stmt = select(PaymentMethod).where(PaymentMethod.id == payment_method_id)
    res = await db.execute(stmt)
    m = res.scalar_one_or_none()
    if not m:
        raise HTTPException(status_code=404, detail="Payment method not found")
    
    if payload.name is not None:
        m.name = payload.name
    if payload.type is not None:
        m.type = payload.type
    if payload.provider is not None:
        m.provider = payload.provider
    if payload.account_number is not None:
        m.account_number = payload.account_number
    if payload.is_active is not None:
        m.is_active = payload.is_active
    
    await db.commit()
    await db.refresh(m)
    return PaymentMethodResponse(
        id=str(m.id),
        name=m.name,
        type=m.type,
        provider=m.provider,
        account_number=m.account_number,
        is_active=m.is_active
    )


@router.delete('/{payment_method_id}')
async def delete_payment_method(
    payment_method_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a payment method (DELETE)"""
    stmt = select(PaymentMethod).where(PaymentMethod.id == payment_method_id)
    res = await db.execute(stmt)
    m = res.scalar_one_or_none()
    if not m:
        raise HTTPException(status_code=404, detail="Payment method not found")
    
    await db.delete(m)
    await db.commit()
    return {"message": "Payment method deleted successfully"}
