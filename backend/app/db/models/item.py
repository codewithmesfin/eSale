from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric, UniqueConstraint, CheckConstraint, Date
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class Item(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    type = Column(String(20), nullable=False)
    item_code = Column(String(100), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    unit = Column(String(20))
    harmonization_code = Column(String(50))  # DOCUMENT.md field
    nature_of_supplies = Column(String(50), default='goods')  # DOCUMENT.md field: goods/services
    is_service = Column(Boolean, default=False)  # DOCUMENT.md field
    is_stock_item = Column(Boolean, default=True)
    is_taxable = Column(Boolean, default=True)
    default_tax_code = Column(String(50))
    default_price = Column(Numeric(18,2), default=0)
    cost_price = Column(Numeric(18,2), default=0)
    status = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        UniqueConstraint('tenant_id','item_code', name='uq_item_code_tenant'),
        CheckConstraint("type in ('product','service')", name='ck_item_type'),
    )

class ItemPrice(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='CASCADE'))
    currency = Column(String(10), default='ETB')
    unit_price = Column(Numeric(18,2), nullable=False)
    valid_from = Column(Date)
    valid_to = Column(Date)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
