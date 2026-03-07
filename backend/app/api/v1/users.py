from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4

from app.db.session import get_db
from app.db.models.user import User
from app.schemas.user import UserCreate, UserRead
from app.core.security import get_password_hash

router = APIRouter()

@router.post('/', response_model=UserRead)
async def create_user(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    exists = await db.execute(select(User).where(User.email == payload.email))
    if exists.scalar_one_or_none():
        raise HTTPException(status_code=400, detail='Email already registered')
    user = User(id=uuid4(), email=payload.email, password_hash=get_password_hash(payload.password), first_name=payload.first_name, last_name=payload.last_name)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@router.get('/', response_model=list[UserRead])
async def list_users(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(User))
    return list(res.scalars())
