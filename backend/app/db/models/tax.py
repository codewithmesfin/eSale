from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric, UniqueConstraint, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class TaxCode(Base):
    """Tax Code - DOCUMENT.md taxes table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))  # DOCUMENT.md field
    code = Column(String(50), nullable=False)
    description = Column(Text)
    rate = Column(Numeric(5,2), default=0)
    tax_type = Column(String(50))  # DOCUMENT.md: tax_type
    harmonized_code = Column(String(50))  # DOCUMENT.md: harmonized_code
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        UniqueConstraint('tenant_id','code', name='uq_taxcode_tenant_code'),
        CheckConstraint("tax_type in ('VAT','EXCISE','WITHHOLD')", name='ck_taxcode_taxtype'),
    )
