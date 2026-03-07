from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric, UniqueConstraint, Integer
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class Invoice(Base):
    """Invoice - DOCUMENT.md invoices table with all fields"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    irn = Column(String(255), unique=True)  # Invoice Reference Number
    invoice_number = Column(String(100), nullable=False)
    document_type = Column(String(10), default='INV')  # DOCUMENT.md: document_type
    document_reason = Column(String(255))  # DOCUMENT.md field
    document_date = Column(DateTime(timezone=True))  # DOCUMENT.md field
    transaction_type = Column(String(50), default='B2B')  # DOCUMENT.md: transaction_type
    payment_mode = Column(String(50))  # DOCUMENT.md field
    payment_term = Column(String(50))  # DOCUMENT.md field
    previous_irn = Column(String(255))  # DOCUMENT.md: previous_irn
    related_document = Column(String(255))  # DOCUMENT.md: related_document
    currency = Column(String(10), default='ETB')
    exchange_rate = Column(Numeric(18,6), default=1)
    customer_id = Column(UUID(as_uuid=True), ForeignKey('party.id', ondelete='RESTRICT'))
    order_id = Column(UUID(as_uuid=True), ForeignKey('order.id'))  # DOCUMENT.md field
    issue_date = Column(DateTime(timezone=True), server_default=func.now())
    due_date = Column(DateTime(timezone=True))
    status = Column(String(20), default='draft')
    subtotal = Column(Numeric(18,2), default=0)
    discount_total = Column(Numeric(18,2), default=0)
    tax_total = Column(Numeric(18,2), default=0)
    excise_total = Column(Numeric(18,2), default=0)  # DOCUMENT.md: excise_value
    withhold_total = Column(Numeric(18,2), default=0)  # DOCUMENT.md: transaction_withhold_value + income_withhold_value
    grand_total = Column(Numeric(18,2), default=0)
    cashier_name = Column(String(100))  # DOCUMENT.md field
    invoice_counter = Column(Integer)  # DOCUMENT.md field
    sales_person_name = Column(String(100))  # DOCUMENT.md field
    system_number = Column(String(100))  # DOCUMENT.md field
    system_type = Column(String(50))  # DOCUMENT.md field
    version = Column(String(20))  # DOCUMENT.md field
    created_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    cancelled_at = Column(DateTime(timezone=True))

class InvoiceItem(Base):
    """Invoice line items - DOCUMENT.md invoice_items table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='CASCADE'))
    line_number = Column(Integer, nullable=False)
    item_id = Column(UUID(as_uuid=True), ForeignKey('item.id', ondelete='RESTRICT'))
    item_code = Column(String(100))
    product_description = Column(Text)
    quantity = Column(Numeric(18,2), default=1)
    unit = Column(String(20))
    unit_price = Column(Numeric(18,2), default=0)
    discount = Column(Numeric(18,2), default=0)
    pre_tax_value = Column(Numeric(18,2), default=0)
    tax_code = Column(String(50))
    tax_amount = Column(Numeric(18,2), default=0)
    excise_tax_value = Column(Numeric(18,2), default=0)
    harmonization_code = Column(String(50))  # DOCUMENT.md field
    nature_of_supplies = Column(String(50), default='goods')  # DOCUMENT.md field
    total_line_amount = Column(Numeric(18,2), default=0)
    __table_args__ = (UniqueConstraint('invoice_id','line_number', name='uq_invoice_line'),)
