from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.rbac import TenantUser

router = APIRouter()

@router.post('/', response_model=dict)
async def create_tenant_user(tenant_id: str, user_id: str, role_id: str, db: AsyncSession = Depends(get_db)):
    tu = TenantUser(id=uuid4(), tenant_id=tenant_id, user_id=user_id, role_id=role_id, status=True)
    db.add(tu)
    await db.commit()
    await db.refresh(tu)
    return {"id": str(tu.id)}

@router.get('/', response_model=list[dict])
async def list_tenant_users(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(TenantUser))
    return [{"id": str(x.id), "tenant_id": str(x.tenant_id), "user_id": str(x.user_id), "role_id": str(x.role_id)} for x in res.scalars()]
