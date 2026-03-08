from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.rbac import Permission
from app.schemas.rbac import PermissionCreate, PermissionRead

router = APIRouter()

@router.post('/', response_model=PermissionRead)
async def create_permission(payload: PermissionCreate, db: AsyncSession = Depends(get_db)):
    perm = Permission(id=uuid4(), resource=payload.resource, action=payload.action, description=payload.description)
    db.add(perm)
    await db.commit()
    await db.refresh(perm)
    return perm

@router.get('/', response_model=list[PermissionRead])
async def list_permissions(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Permission))
    return list(res.scalars())
