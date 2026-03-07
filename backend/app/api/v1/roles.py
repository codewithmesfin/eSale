from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.rbac import Role
from app.schemas.rbac import RoleCreate, RoleRead

router = APIRouter()

@router.post('/', response_model=RoleRead)
async def create_role(payload: RoleCreate, db: AsyncSession = Depends(get_db)):
    role = Role(id=uuid4(), name=payload.name, description=payload.description)
    db.add(role)
    await db.commit()
    await db.refresh(role)
    return role

@router.get('/', response_model=list[RoleRead])
async def list_roles(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(Role))
    return list(res.scalars())
