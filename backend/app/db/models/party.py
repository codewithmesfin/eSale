from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class Party(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    type = Column(String(20), nullable=False)
    legal_name = Column(String(255), nullable=False)
    tin = Column(String(50))
    vat_number = Column(String(50))
    id_type = Column(String(50))
    id_number = Column(String(50))
    email = Column(String(255))
    phone = Column(String(50))
    country = Column(String(50))
    region = Column(String(50))
    zone = Column(String(50))
    wereda = Column(String(50))
    kebele = Column(String(50))
    city = Column(String(50))
    house_number = Column(String(50))
    address = Column(Text)
    status = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        CheckConstraint("type IN ('customer','supplier')", name='ck_party_type'),
    )
