from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class ApiCredential(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    name = Column(String(255), nullable=False)
    api_key = Column(String(255), unique=True, nullable=False)
    api_secret_hash = Column(Text, nullable=False)
    allowed_ips = Column(Text)
    rate_limit_per_minute = Column(Integer, default=1000)
    is_active = Column(Boolean, default=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    last_used_at = Column(DateTime(timezone=True))

class EInvoiceCredential(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    client_id = Column(String(255), nullable=False)
    client_secret = Column(Text, nullable=False)
    api_key = Column(Text, nullable=False)
    tin = Column(String(50), nullable=False)
    vat_number = Column(String(50))
    environment = Column(String(50), default='sandbox')
    base_url = Column(Text)
    token_endpoint = Column(Text)
    certificate_file_id = Column(UUID(as_uuid=True))
    is_active = Column(Boolean, default=True)
    last_token_refresh = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
