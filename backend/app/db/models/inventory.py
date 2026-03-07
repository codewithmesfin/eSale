from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class InventoryLedger(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='RESTRICT'))
    warehouse_id = Column(UUID(as_uuid=True), ForeignKey('warehouse.id', ondelete='RESTRICT'))
    transaction_type = Column(String(50), nullable=False)
    reference_type = Column(String(50))
    reference_id = Column(UUID(as_uuid=True))
    quantity_in = Column(Numeric(18,2), default=0)
    quantity_out = Column(Numeric(18,2), default=0)
    unit_cost = Column(Numeric(18,2), default=0)
    balance_after = Column(Numeric(18,2), default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
