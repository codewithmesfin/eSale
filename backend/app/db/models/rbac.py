from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, UniqueConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from app.db.models.base import Base

class Role(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    name = Column(String(100), nullable=False)
    description = Column(Text)
    is_system = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Permission(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    resource = Column(String(100), nullable=False)
    action = Column(String(100), nullable=False)
    description = Column(Text)

class RolePermission(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    role_id = Column(UUID(as_uuid=True), ForeignKey('role.id', ondelete='CASCADE'))
    permission_id = Column(UUID(as_uuid=True), ForeignKey('permission.id', ondelete='CASCADE'))
    __table_args__ = (UniqueConstraint('role_id', 'permission_id', name='uq_role_permission'),)

class TenantUser(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    user_id = Column(UUID(as_uuid=True), ForeignKey('user.id', ondelete='CASCADE'))
    role_id = Column(UUID(as_uuid=True), ForeignKey('role.id', ondelete='CASCADE'))
    status = Column(Boolean, default=True)
    joined_at = Column(DateTime(timezone=True), server_default=func.now())
    invited_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
