from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class Tenant(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    name = Column(String(255), nullable=False)
    legal_name = Column(String(255))
    tin = Column(String(50))
    vat_number = Column(String(50))
    country = Column(String(50))
    region = Column(String(50))
    city = Column(String(50))
    zone = Column(String(50))
    wereda = Column(String(50))
    kebele = Column(String(50))
    address = Column(Text)
    phone = Column(String(50))
    email = Column(String(255))
    currency = Column(String(10), default='ETB')
    timezone = Column(String(50), default='Africa/Addis_Ababa')
    logo_file_id = Column(UUID(as_uuid=True))
    status = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
