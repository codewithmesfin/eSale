from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.session import get_db
from app.db.models.extra_docs import ActivityLog

router = APIRouter()

@router.get('/', response_model=list[dict])
async def list_activity_logs(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(ActivityLog))
    return [{"id": str(x.id), "event": x.event, "details": x.details} for x in res.scalars()]
