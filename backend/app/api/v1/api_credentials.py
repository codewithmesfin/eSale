from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from pydantic import BaseModel

from app.db.session import get_db
from app.db.models.credentials import ApiCredential
from app.core.security import get_password_hash

router = APIRouter()


class ApiCredentialCreate(BaseModel):
    name: str

@router.post('/', response_model=dict)
async def create_api_credential(payload: ApiCredentialCreate, db: AsyncSession = Depends(get_db)):
    api_key = uuid4().hex
    secret = uuid4().hex
    cred = ApiCredential(id=uuid4(), tenant_id=None, name=payload.name, api_key=api_key, api_secret_hash=get_password_hash(secret))
    db.add(cred)
    await db.commit()
    await db.refresh(cred)
    # Return secret only once (for testing). In production, deliver out-of-band.
    return {"id": str(cred.id), "name": cred.name, "api_key": cred.api_key, "secret": secret}

@router.get('/', response_model=list[dict])
async def list_api_credentials(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(ApiCredential))
    return [{"id": str(c.id), "name": c.name, "api_key": c.api_key} for c in res.scalars()]
