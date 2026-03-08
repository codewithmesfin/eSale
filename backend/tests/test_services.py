import pytest
from uuid import uuid4
from fastapi import HTTPException
from app.services.idempotency import ensure_idempotency
from app.services.audit import audit_log
from app.db.models.tenant import Tenant
from app.db.models.user import User
from sqlalchemy import insert, select
from app.db.models.audit import AuditLog

@pytest.mark.anyio
async def test_idempotency_and_audit(db_session):
    tenant_id = uuid4()
    user_id = uuid4()
    # Seed tenant and user
    await db_session.execute(insert(Tenant).values({Tenant.id.key: tenant_id, Tenant.name.key: 'T1'}))
    await db_session.execute(insert(User).values({User.id.key: user_id, User.email.key: f"u_{uuid4().hex[:6]}@ex.com", User.password_hash.key: 'x'}))
    await db_session.commit()

    # Idempotency OK on first
    key = f"key-{uuid4().hex[:6]}"
    rec = await ensure_idempotency(db_session, tenant_id=tenant_id, key=key, request_hash='abc')
    assert rec.key == key

    # Duplicate raises
    with pytest.raises(HTTPException) as ei:
        await ensure_idempotency(db_session, tenant_id=tenant_id, key=key, request_hash='abc')
    assert ei.value.status_code == 409

    # Audit log writes
    await audit_log(db_session, tenant_id=tenant_id, user_id=user_id, action='create', resource_type='item', resource_id=uuid4(), new_values={"name": "A"})
    res = await db_session.execute(select(AuditLog))
    rows = list(res.scalars())
    assert len(rows) >= 1
