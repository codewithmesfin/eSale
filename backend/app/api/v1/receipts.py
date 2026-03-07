from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID, uuid4
from typing import List
from datetime import datetime

from app.db.session import get_db
from app.db.models.receipt import SalesReceipt
from app.db.models.user import User
from app.schemas.receipt import SalesReceiptCreate, SalesReceiptRead
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=SalesReceiptRead)
async def create_receipt(
    payload: SalesReceiptCreate, 
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new sales receipt (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    r = SalesReceipt(
        id=uuid4(), 
        tenant_id=tenant_id, 
        receipt_number=payload.receipt_number, 
        receipt_type=payload.receipt_type,
        reason=payload.reason,
        receipt_date=payload.receipt_date or datetime.utcnow(),
        manual_receipt_number=payload.manual_receipt_number,
        source_system_type=payload.source_system_type,
        source_system_number=payload.source_system_number,
        currency=payload.currency,
        exchange_rate=payload.exchange_rate,
        collected_amount=payload.collected_amount,
        seller_tin=payload.seller_tin,
        invoice_id=payload.invoice_id,
        payment_mode=payload.payment_mode,
        cheque_number=payload.cheque_number,
        cpo_number=payload.cpo_number,
        document_number=payload.document_number,
        collector_name=payload.collector_name,
        payment_service_provider=payload.payment_service_provider,
        other_payment_service_provider_name=payload.other_payment_service_provider_name,
        account_number=payload.account_number,
        transaction_number=payload.transaction_number
    )
    db.add(r)
    await db.commit()
    await db.refresh(r)
    return r


@router.get('/', response_model=List[SalesReceiptRead])
async def list_receipts(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all sales receipts (READ LIST)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    stmt = select(SalesReceipt)
    if tenant_id:
        stmt = stmt.where(SalesReceipt.tenant_id == tenant_id)
    stmt = stmt.offset(skip).limit(limit)
    
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{receipt_id}', response_model=SalesReceiptRead)
async def get_receipt(
    receipt_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific sales receipt by ID (READ ONE)"""
    stmt = select(SalesReceipt).where(SalesReceipt.id == receipt_id)
    res = await db.execute(stmt)
    receipt = res.scalar_one_or_none()
    if not receipt:
        raise HTTPException(status_code=404, detail="Receipt not found")
    return receipt
