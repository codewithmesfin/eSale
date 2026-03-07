from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.rbac import RolePermission

router = APIRouter()

@router.post('/', response_model=dict)
async def create_role_permission(role_id: str, permission_id: str, db: AsyncSession = Depends(get_db)):
    rp = RolePermission(id=uuid4(), role_id=role_id, permission_id=permission_id)
    db.add(rp)
    await db.commit()
    await db.refresh(rp)
    return {"id": str(rp.id)}

@router.get('/', response_model=list[dict])
async def list_role_permissions(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(RolePermission))
    return [{"id": str(x.id), "role_id": str(x.role_id), "permission_id": str(x.permission_id)} for x in res.scalars()]
