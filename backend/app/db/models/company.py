from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class Company(Base):
    """Company/branch within a tenant - maps to DOCUMENT.md companies table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    name = Column(String(255), nullable=False)
    legal_name = Column(String(255))
    tin = Column(String(50))
    vat_number = Column(String(50))
    is_main_company = Column(Boolean, default=True)
    is_active = Column(Boolean, default=True)
    address = Column(Text)
    phone = Column(String(50))
    email = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
