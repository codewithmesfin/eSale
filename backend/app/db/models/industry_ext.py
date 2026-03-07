from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric, UniqueConstraint, Integer
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from app.db.models.base import Base

class Ingredient(Base):
    """Ingredients or Components for Items (BOM)"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))

    # The final product (e.g. "Pizza")
    parent_item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='CASCADE'))

    # The component (e.g. "Flour")
    component_item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='RESTRICT'))

    # Quantity required
    quantity = Column(Numeric(18,4), nullable=False)
    unit = Column(String(20))

    # Allow users to name this mapping (e.g. "Bill of Materials", "Recipe")
    configuration_name = Column(String(100), default='Bill of Materials')

    created_at = Column(DateTime(timezone=True), server_default=func.now())

class WaiterShift(Base):
    """Tracking waiters and tables in restaurant scenarios"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    user_id = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    table_number = Column(String(20))
    order_id = Column(UUID(as_uuid=True), ForeignKey('order.id'))
    status = Column(String(20), default='active') # active, completed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
