from fastapi import Depends, HTTPException, status, Header, Security
from fastapi.security import OAuth2PasswordBearer, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID
import logging

from app.db.session import get_db
from app.db.models.user import User
from app.db.models.rbac import TenantUser, RolePermission, Permission
from app.core.security import verify_token

# Use OAuth2PasswordBearer for login endpoint token acquisition
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/api/v1/auth/login")

# Use HTTPBearer for more generic "Authorization: Bearer <token>" access
bearer_scheme = HTTPBearer(auto_error=False)

logger = logging.getLogger(__name__)

# Parse Authorization header - supports both Header and HTTPBearer
async def get_current_user(
    db: AsyncSession = Depends(get_db),
    authorization: str | None = Header(default=None, alias="Authorization"),
    bearer_token: str | None = Security(bearer_scheme),
) -> User:
    # If no Header token, try HTTPBearer token (it returns just the token, not the full header)
    token = authorization
    if not token and bearer_token:
        token = f"Bearer {bearer_token}"  # HTTPBearer returns just the token
    
    logger.debug(f"Authorization header received: {repr(token)[:50]}...")
    if not token or not token.lower().startswith("bearer "):
        logger.warning(f"Missing or invalid Authorization header. Value: {repr(token)}")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing or invalid Authorization header")
    token = token.split(" ", 1)[1]
    logger.debug(f"Token extracted, length: {len(token)}")
    payload = verify_token(token, expected_type="access")
    if not payload:
        logger.warning(f"Token verification failed for token: {token[:20]}...")
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
    email = payload.get("sub")
    logger.debug(f"Token valid for user: {email}")
    stmt = select(User).where(User.email == email)
    res = await db.execute(stmt)
    user = res.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=401, detail="User not found")
    return user

async def require_permission(resource: str, action: str, tenant_id: UUID, db: AsyncSession, user: User):
    if user.is_super_admin:
        return True
    stmt_role = select(TenantUser).where(TenantUser.user_id == user.id, TenantUser.tenant_id == tenant_id)
    tr = await db.execute(stmt_role)
    tenant_user = tr.scalar_one_or_none()
    if tenant_user is None:
        raise HTTPException(status_code=403, detail="User not in tenant")
    stmt = (
        select(RolePermission)
        .join(Permission, Permission.id == RolePermission.permission_id)
        .where(RolePermission.role_id == tenant_user.role_id, Permission.resource == resource, Permission.action == action)
    )
    rp = await db.execute(stmt)
    if rp.scalar_one_or_none() is None:
        raise HTTPException(status_code=403, detail="Forbidden")
    return True
