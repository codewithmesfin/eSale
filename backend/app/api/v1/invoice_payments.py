from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.payment import InvoicePayment

router = APIRouter()

@router.post('/', response_model=dict)
async def create_invoice_payment(invoice_id: str, payment_id: str, amount_applied: float, db: AsyncSession = Depends(get_db)):
    ip = InvoicePayment(id=uuid4(), tenant_id=None, invoice_id=invoice_id, payment_id=payment_id, amount_applied=amount_applied)
    db.add(ip)
    await db.commit()
    await db.refresh(ip)
    return {"id": str(ip.id), "invoice_id": str(ip.invoice_id), "payment_id": str(ip.payment_id), "amount_applied": float(ip.amount_applied)}

@router.get('/', response_model=list[dict])
async def list_invoice_payments(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(InvoicePayment))
    return [{"id": str(x.id), "invoice_id": str(x.invoice_id), "payment_id": str(x.payment_id), "amount_applied": float(x.amount_applied)} for x in res.scalars()]
