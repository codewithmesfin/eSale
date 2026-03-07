from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Numeric, Boolean, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class WithholdingReceipt(Base):
    """Withholding Receipt - DOCUMENT.md withholding_receipts table with all fields"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    receipt_number = Column(String(100), unique=True, nullable=False)
    reason = Column(Text)
    receipt_counter = Column(Numeric)
    manual_receipt_number = Column(String(50))
    source_system_type = Column(String(50))
    source_system_number = Column(String(50))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='SET NULL'))
    customer_id = Column(UUID(as_uuid=True), ForeignKey('party.id', ondelete='RESTRICT'))
    currency = Column(String(10), default='ETB')
    exchange_rate = Column(Numeric(18,6), default=1)
    pre_tax_amount = Column(Numeric(18,2))  # DOCUMENT.md field
    withheld_amount = Column(Numeric(18,2))  # DOCUMENT.md field
    withholding_type = Column(String(50))  # DOCUMENT.md field
    tax_rate = Column(Numeric(5,2))  # DOCUMENT.md field
    tax_code = Column(String(50))
    amount = Column(Numeric(18,2), nullable=False)  # Keep for backward compatibility
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class CreditNote(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='RESTRICT'))
    reason = Column(Text)
    amount = Column(Numeric(18,2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class DebitNote(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='RESTRICT'))
    reason = Column(Text)
    amount = Column(Numeric(18,2), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ReturnNote(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='RESTRICT'))
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='RESTRICT'))
    quantity = Column(Numeric(18,2), nullable=False)
    reason = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ActivityLog(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    user_id = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    event = Column(String(100), nullable=False)
    details = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Discounts (Promotion / Coupon / Gift Card) - DOCUMENT.md discounts
class Discount(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    name = Column(String(255), nullable=False)
    type = Column(String(50))  # PROMOTION, COUPON, GIFT_CARD
    level = Column(String(50))  # ITEM, ITEM_CATEGORY, CUSTOMER, INVOICE
    value = Column(Numeric(18, 2), default=0)
    start_date = Column(DateTime(timezone=True))
    end_date = Column(DateTime(timezone=True))
    usage_limit = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class DiscountApplication(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    discount_id = Column(UUID(as_uuid=True), ForeignKey('discount.id', ondelete='CASCADE'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='CASCADE'))
    order_item_id = Column(UUID(as_uuid=True), ForeignKey('orderitem.id', ondelete='SET NULL'))
    applied_value = Column(Numeric(18, 2), default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


# Bill of Materials / Recipes - DOCUMENT.md bill_of_materials, bom_items
class BillOfMaterials(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='RESTRICT'))
    name = Column(String(255))
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class BOMItem(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    bom_id = Column(UUID(as_uuid=True), ForeignKey('billofmaterials.id', ondelete='CASCADE'))
    ingredient_item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='RESTRICT'))
    quantity = Column(Numeric(18, 2), default=0)
    unit = Column(String(50))


# Restaurant features (Tables / Waiters / Assignments) - DOCUMENT.md restaurant_tables, waiter_assignments
class RestaurantTable(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    name = Column(String(100), nullable=False)
    seats = Column(Integer)


class WaiterAssignment(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    shift_id = Column(UUID(as_uuid=True), ForeignKey('posshift.id', ondelete='RESTRICT'))
    waiter_id = Column(UUID(as_uuid=True), ForeignKey('user.id', ondelete='RESTRICT'))
    table_id = Column(UUID(as_uuid=True), ForeignKey('restauranttable.id', ondelete='RESTRICT'))
