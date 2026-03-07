from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.receipt import SalesReceipt
from app.schemas.receipt import SalesReceiptCreate, SalesReceiptRead

router = APIRouter()

@router.post('/', response_model=SalesReceiptRead)
async def create_receipt(payload: SalesReceiptCreate, db: AsyncSession = Depends(get_db)):
    r = SalesReceipt(id=uuid4(), tenant_id=None, receipt_number=payload.receipt_number, collected_amount=payload.collected_amount)
    db.add(r)
    await db.commit()
    await db.refresh(r)
    return r

@router.get('/', response_model=list[SalesReceiptRead])
async def list_receipts(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(SalesReceipt))
    return list(res.scalars())
