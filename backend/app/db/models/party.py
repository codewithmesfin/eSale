from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class Party(Base):
    """Party - customers, suppliers - DOCUMENT.md parties table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    type = Column(String(20), nullable=False)  # customer, supplier
    name = Column(String(255))  # DOCUMENT.md: name field
    tax_id = Column(String(50))  # DOCUMENT.md field
    city = Column(String(50))  # DOCUMENT.md field
    email = Column(String(255))
    house_number = Column(String(50))  # DOCUMENT.md field
    id_number = Column(String(50))  # DOCUMENT.md field
    id_type = Column(String(50))
    tin = Column(String(50))  # DOCUMENT.md: tin field
    legal_name = Column(String(255), nullable=False)
    phone = Column(String(50))
    region = Column(String(50))  # DOCUMENT.md field
    country = Column(String(50))  # DOCUMENT.md field
    zone = Column(String(50))  # DOCUMENT.md field
    kebele = Column(String(50))  # DOCUMENT.md field
    vat_number = Column(String(50))
    wereda = Column(String(50))  # DOCUMENT.md field
    address = Column(Text)
    status = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        CheckConstraint("type IN ('customer','supplier')", name='ck_party_type'),
    )
