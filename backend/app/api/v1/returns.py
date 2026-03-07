from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.extra_docs import ReturnNote

router = APIRouter()

@router.post('/', response_model=dict)
async def create_return(invoice_id: str, item_id: str, quantity: float, reason: str = None, db: AsyncSession = Depends(get_db)):
    r = ReturnNote(id=uuid4(), tenant_id=None, invoice_id=invoice_id, item_id=item_id, quantity=quantity, reason=reason)
    db.add(r)
    await db.commit()
    await db.refresh(r)
    return {"id": str(r.id)}

@router.get('/', response_model=list[dict])
async def list_returns(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(ReturnNote))
    return [{"id": str(x.id), "invoice_id": str(x.invoice_id), "item_id": str(x.item_id), "quantity": float(x.quantity)} for x in res.scalars()]
