from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from app.db.models.idempotency import IdempotencyKey

async def ensure_idempotency(db: AsyncSession, *, tenant_id, key: str, request_hash: str):
    # If key exists, reject to avoid duplicate processing (simple scaffold behavior)
    res = await db.execute(select(IdempotencyKey).where(IdempotencyKey.key == key))
    if res.scalar_one_or_none():
        raise HTTPException(status_code=409, detail="Duplicate request (idempotency)")
    rec = IdempotencyKey(id=uuid4(), tenant_id=tenant_id, key=key, request_hash=request_hash)
    db.add(rec)
    await db.commit()
    return rec
