from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric, UniqueConstraint, Integer
from sqlalchemy.dialects.postgresql import UUID, JSONB
from sqlalchemy.sql import func
from app.db.models.base import Base


class ItemVariant(Base):
    """Item variants for products with different sizes, colors, etc. - DOCUMENT.md item_variants"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))  # DOCUMENT.md field
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='CASCADE'))
    sku = Column(String(100), nullable=False)
    barcode = Column(String(100))
    attributes = Column(JSONB, default={})  # e.g., {"color": "red", "size": "L"}
    unit = Column(String(20))
    default_price = Column(Numeric(18, 2), default=0)
    cost_price = Column(Numeric(18, 2), default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    __table_args__ = (
        UniqueConstraint('tenant_id', 'sku', name='uq_item_variant_sku_tenant'),
    )


class Order(Base):
    """Customer orders - DOCUMENT.md orders table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    order_number = Column(String(100), nullable=False)
    customer_id = Column(UUID(as_uuid=True), ForeignKey('party.id', ondelete='RESTRICT'))
    status = Column(String(20), default='pending')  # pending, confirmed, processing, shipped, delivered, cancelled
    total = Column(Numeric(18, 2), default=0)  # DOCUMENT.md: total field
    order_date = Column(DateTime(timezone=True), server_default=func.now())
    expected_delivery_date = Column(DateTime(timezone=True))
    subtotal = Column(Numeric(18, 2), default=0)
    discount_total = Column(Numeric(18, 2), default=0)
    tax_total = Column(Numeric(18, 2), default=0)
    grand_total = Column(Numeric(18, 2), default=0)
    notes = Column(Text)
    created_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())


class OrderItem(Base):
    """Order line items - DOCUMENT.md order_items table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    order_id = Column(UUID(as_uuid=True), ForeignKey('order.id', ondelete='CASCADE'))
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='RESTRICT'))
    item_variant_id = Column(UUID(as_uuid=True), ForeignKey('itemvariant.id', ondelete='SET NULL'))
    bom_id = Column(UUID(as_uuid=True), ForeignKey('billofmaterials.id'))  # DOCUMENT.md: bom_id
    line_number = Column(Integer, nullable=False)
    product_description = Column(Text)
    quantity = Column(Numeric(18, 2), nullable=False)
    unit = Column(String(20))
    unit_price = Column(Numeric(18, 2), default=0)
    discount = Column(Numeric(18, 2), default=0)
    excise_tax_value = Column(Numeric(18, 2), default=0)  # DOCUMENT.md field
    tax_code = Column(String(50))
    tax_amount = Column(Numeric(18, 2), default=0)
    pre_tax_value = Column(Numeric(18, 2), default=0)  # DOCUMENT.md field
    total_line_amount = Column(Numeric(18, 2), default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        UniqueConstraint('order_id', 'line_number', name='uq_order_line'),
    )


class POSTerminal(Base):
    """Point of Sale Terminals - DOCUMENT.md pos_terminals table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    name = Column(String(100), nullable=False)
    terminal_code = Column(String(50), unique=True)
    location = Column(String(255))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class POSShift(Base):
    """POS Shift - opening and closing cash tracking - DOCUMENT.md pos_shifts table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    pos_terminal_id = Column(UUID(as_uuid=True), ForeignKey('posterminal.id', ondelete='RESTRICT'))
    opened_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    opened_at = Column(DateTime(timezone=True), server_default=func.now())
    opening_cash = Column(Numeric(18, 2), default=0)
    expected_cash = Column(Numeric(18, 2), default=0)
    actual_cash = Column(Numeric(18, 2), default=0)
    closed_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    closed_at = Column(DateTime(timezone=True))
    status = Column(String(20), default='open')  # open, closed
    notes = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class POSShiftTransaction(Base):
    """Transactions within a POS shift - DOCUMENT.md pos_shift_transactions table"""
    id = Column(Integer, primary_key=True, autoincrement=True)  # BIGSERIAL in DOC
    shift_id = Column(UUID(as_uuid=True), ForeignKey('posshift.id', ondelete='CASCADE'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='SET NULL'))
    payment_id = Column(UUID(as_uuid=True), ForeignKey('payment.id', ondelete='SET NULL'))
    transaction_type = Column(String(20), nullable=False)  # sale, refund, cash_in, cash_out
    amount = Column(Numeric(18, 2), nullable=False)
    reference_number = Column(String(100))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
