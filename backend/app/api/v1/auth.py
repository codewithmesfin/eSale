from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import Optional
from pydantic import BaseModel, EmailStr

from app.db.session import get_db
from app.db.models.user import User
from app.core.security import verify_password, create_access_token, create_refresh_token, get_password_hash, verify_token
from app.schemas.user import Token, UserCreate, UserRead
from app.api.deps import get_current_user
from app.cache.redis import redis_client
from app.core.config import get_settings

router = APIRouter()

@router.post('/signup', response_model=UserRead, status_code=status.HTTP_201_CREATED)
async def signup(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    exists = await db.execute(select(User).where(User.email == payload.email))
    if exists.scalar_one_or_none():
        raise HTTPException(status_code=400, detail='Email already registered')
    user = User(
        id=uuid4(),
        email=payload.email,
        password_hash=get_password_hash(payload.password),
        first_name=payload.first_name,
        last_name=payload.last_name,
        is_active=True,
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user

@router.post('/login', response_model=Token)
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: AsyncSession = Depends(get_db)):
    stmt = select(User).where(User.email == form_data.username)
    res = await db.execute(stmt)
    user = res.scalar_one_or_none()
    if not user or not verify_password(form_data.password, user.password_hash):
        raise HTTPException(status_code=400, detail='Incorrect username or password')
    access_token, _ = create_access_token(subject_email=user.email, user_id=str(user.id))
    refresh_token, rjti = create_refresh_token(subject_email=user.email, user_id=str(user.id))
    ttl = get_settings().refresh_token_expire_minutes * 60
    await redis_client.setex(f"refresh:{rjti}", ttl, str(user.id))
    return Token(access_token=access_token, refresh_token=refresh_token)

@router.get('/me', response_model=UserRead)
async def me(current_user: User = Depends(get_current_user)):
    return current_user

class PasswordResetRequest(BaseModel):
    email: EmailStr

class PasswordResetSubmit(BaseModel):
    token: str
    new_password: str

@router.post('/request-password-reset')
async def request_password_reset(payload: PasswordResetRequest, db: AsyncSession = Depends(get_db)):
    stmt = select(User).where(User.email == payload.email)
    res = await db.execute(stmt)
    user = res.scalar_one_or_none()
    if not user:
        return {"message": "If the email exists, a reset link has been sent"}
    token = uuid4().hex
    await redis_client.setex(f"pwdreset:{token}", 900, user.email)
    return {"message": "Reset token generated", "token": token}

@router.post('/reset-password')
async def reset_password(payload: PasswordResetSubmit, db: AsyncSession = Depends(get_db)):
    key = f"pwdreset:{payload.token}"
    email = await redis_client.get(key)
    if not email:
        raise HTTPException(status_code=400, detail="Invalid or expired token")
    stmt = select(User).where(User.email == email)
    res = await db.execute(stmt)
    user = res.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=400, detail="User not found")
    user.password_hash = get_password_hash(payload.new_password)
    await db.commit()
    await redis_client.delete(key)
    return {"message": "Password updated"}

class RefreshRequest(BaseModel):
    refresh_token: str

@router.post('/refresh', response_model=Token)
async def refresh(payload: RefreshRequest):
    data = verify_token(payload.refresh_token, expected_type="refresh")
    if not data:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    jti = data.get("jti")
    user_id = data.get("uid")
    if not jti or not user_id:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    user_id_stored = await redis_client.get(f"refresh:{jti}")
    if not user_id_stored or user_id_stored != user_id:
        raise HTTPException(status_code=401, detail="Refresh token expired or revoked")
    # Rotate refresh token
    await redis_client.delete(f"refresh:{jti}")
    access_token, _ = create_access_token(subject_email=data.get("sub"), user_id=user_id)
    new_refresh_token, new_jti = create_refresh_token(subject_email=data.get("sub"), user_id=user_id)
    ttl = get_settings().refresh_token_expire_minutes * 60
    await redis_client.setex(f"refresh:{new_jti}", ttl, user_id)
    return Token(access_token=access_token, refresh_token=new_refresh_token)
