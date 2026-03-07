from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.tenant import Tenant
from app.schemas.tenant import TenantCreate, TenantRead

router = APIRouter()

@router.post('/', response_model=TenantRead)
async def create_tenant(payload: TenantCreate, db: AsyncSession = Depends(get_db)):
    tenant = Tenant(id=uuid4(), name=payload.name, legal_name=payload.legal_name, email=payload.email)
    db.add(tenant)
    await db.commit()
    await db.refresh(tenant)
    return tenant

@router.get('/', response_model=list[TenantRead])
async def list_tenants(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Tenant))
    return list(res.scalars())
