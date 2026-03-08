from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class InventoryLedger(Base):
    """Inventory Ledger / Stock Ledger - DOCUMENT.md stock_ledger table"""
    id = Column(Integer, primary_key=True, autoincrement=True)  # BIGSERIAL in DOC
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    item_variant_id = Column(UUID(as_uuid=True), ForeignKey('itemvariant.id'))  # DOCUMENT.md: item_variant_id
    warehouse_id = Column(UUID(as_uuid=True), ForeignKey('warehouse.id', ondelete='RESTRICT'))
    qty_change = Column(Numeric(18,2))  # DOCUMENT.md: qty_change - can be positive or negative
    unit_cost = Column(Numeric(18,2), default=0)
    reference_type = Column(String(50))  # DOCUMENT.md: reference_type
    reference_id = Column(UUID(as_uuid=True))  # DOCUMENT.md: reference_id
    source_warehouse_id = Column(UUID(as_uuid=True), ForeignKey('warehouse.id'))  # DOCUMENT.md: source_warehouse_id
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
