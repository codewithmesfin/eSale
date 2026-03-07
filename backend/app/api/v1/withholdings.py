from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.extra_docs import WithholdingReceipt

router = APIRouter()

@router.post('/', response_model=dict)
async def create_withholding(receipt_number: str, amount: float, db: AsyncSession = Depends(get_db)):
    w = WithholdingReceipt(id=uuid4(), tenant_id=None, receipt_number=receipt_number, amount=amount)
    db.add(w)
    await db.commit()
    await db.refresh(w)
    return {"id": str(w.id), "receipt_number": w.receipt_number, "amount": float(w.amount)}

@router.get('/', response_model=list[dict])
async def list_withholdings(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(WithholdingReceipt))
    return [{"id": str(x.id), "receipt_number": x.receipt_number, "amount": float(x.amount)} for x in res.scalars()]
