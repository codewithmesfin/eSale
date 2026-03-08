from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.receipt import SalesReceiptInvoice

router = APIRouter()

@router.post('/', response_model=dict)
async def create_sales_receipt_invoice(receipt_id: str, invoice_irn: str, invoice_paid_amount: float = 0, db: AsyncSession = Depends(get_db)):
    s = SalesReceiptInvoice(id=uuid4(), receipt_id=receipt_id, invoice_irn=invoice_irn, invoice_paid_amount=invoice_paid_amount)
    db.add(s)
    await db.commit()
    await db.refresh(s)
    return {"id": str(s.id), "receipt_id": str(s.receipt_id), "invoice_irn": s.invoice_irn}

@router.get('/', response_model=list[dict])
async def list_sales_receipt_invoices(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(SalesReceiptInvoice))
    return [{"id": str(x.id), "receipt_id": str(x.receipt_id), "invoice_irn": x.invoice_irn} for x in res.scalars()]
