from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.extra_docs import CreditNote

router = APIRouter()

@router.post('/', response_model=dict)
async def create_credit_note(invoice_id: str, amount: float, reason: str = None, db: AsyncSession = Depends(get_db)):
    c = CreditNote(id=uuid4(), tenant_id=None, invoice_id=invoice_id, amount=amount, reason=reason)
    db.add(c)
    await db.commit()
    await db.refresh(c)
    return {"id": str(c.id), "invoice_id": str(c.invoice_id), "amount": float(c.amount)}

@router.get('/', response_model=list[dict])
async def list_credit_notes(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(CreditNote))
    return [{"id": str(x.id), "invoice_id": str(x.invoice_id), "amount": float(x.amount)} for x in res.scalars()]
