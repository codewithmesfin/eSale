from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID, uuid4
from typing import List, Optional

from app.db.session import get_db
from app.db.models.industry_ext import WaiterShift
from app.db.models.user import User
from app.api.deps import get_current_user
from pydantic import BaseModel

router = APIRouter()

class WaiterShiftCreate(BaseModel):
    user_id: UUID
    table_number: str
    order_id: Optional[UUID] = None

class WaiterShiftRead(BaseModel):
    id: UUID
    user_id: UUID
    table_number: str
    order_id: Optional[UUID]
    status: str
    class Config:
        from_attributes = True

from typing import Optional

@router.post('/', response_model=WaiterShiftRead)
async def create_waiter_shift(
    payload: WaiterShiftCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    ws = WaiterShift(
        id=uuid4(),
        tenant_id=tenant_id,
        user_id=payload.user_id,
        table_number=payload.table_number,
        order_id=payload.order_id,
        status='active'
    )
    db.add(ws)
    await db.commit()
    await db.refresh(ws)
    return ws

@router.get('/', response_model=List[WaiterShiftRead])
async def list_waiter_shifts(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    stmt = select(WaiterShift)
    res = await db.execute(stmt)
    return list(res.scalars().all())
