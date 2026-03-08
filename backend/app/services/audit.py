from app.db.models.audit import AuditLog
from uuid import uuid4
from sqlalchemy.ext.asyncio import AsyncSession

async def audit_log(db: AsyncSession, *, tenant_id, user_id, action, resource_type, resource_id, old_values=None, new_values=None, ip_address=None, user_agent=None):
    log = AuditLog(id=uuid4(), tenant_id=tenant_id, user_id=user_id, action=action, resource_type=resource_type, resource_id=resource_id, old_values=old_values, new_values=new_values, ip_address=ip_address, user_agent=user_agent)
    db.add(log)
    await db.commit()
