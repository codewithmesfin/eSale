from datetime import datetime, timedelta, timezone
from typing import Optional, Tuple, Dict, Any
from uuid import uuid4
from jose import jwt, JWTError
from passlib.context import CryptContext
from app.core.config import get_settings

# Use PBKDF2-SHA256 to avoid bcrypt backend issues and 72-byte limit
pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")
ALGORITHM = "HS256"


def create_token(subject_email: str, user_id: str, minutes: int, token_type: str) -> Tuple[str, str]:
    settings = get_settings()
    exp = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    jti = uuid4().hex
    to_encode = {"sub": subject_email, "uid": str(user_id), "type": token_type, "jti": jti, "exp": exp}
    token = jwt.encode(to_encode, settings.secret_key, algorithm=ALGORITHM)
    return token, jti


def create_access_token(subject_email: str, user_id: str, expires_minutes: Optional[int] = None) -> Tuple[str, str]:
    settings = get_settings()
    minutes = expires_minutes if expires_minutes is not None else settings.access_token_expire_minutes
    return create_token(subject_email, user_id, minutes, token_type="access")


def create_refresh_token(subject_email: str, user_id: str, expires_minutes: Optional[int] = None) -> Tuple[str, str]:
    settings = get_settings()
    minutes = expires_minutes if expires_minutes is not None else settings.refresh_token_expire_minutes
    return create_token(subject_email, user_id, minutes, token_type="refresh")


def verify_token(token: str, expected_type: Optional[str] = None) -> Optional[Dict[str, Any]]:
    try:
        payload = jwt.decode(token, get_settings().secret_key, algorithms=[ALGORITHM])
        if expected_type and payload.get("type") != expected_type:
            return None
        return payload
    except JWTError:
        return None


def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
