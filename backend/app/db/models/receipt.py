from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class SalesReceipt(Base):
    """Sales Receipt - DOCUMENT.md sales_receipts table with all fields"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    receipt_number = Column(String(100), unique=True, nullable=False)
    receipt_type = Column(String(50), default='Sales Receipt')
    reason = Column(Text)
    receipt_date = Column(DateTime(timezone=True), server_default=func.now())
    receipt_counter = Column(Numeric)
    manual_receipt_number = Column(String(50))
    source_system_type = Column(String(50))
    source_system_number = Column(String(50))
    currency = Column(String(10), default='ETB')
    exchange_rate = Column(Numeric(18,6), default=1)
    collected_amount = Column(Numeric(18,2), default=0)
    seller_tin = Column(String(50))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id'))  # DOCUMENT.md: multiple receipts per invoice
    payment_mode = Column(String(50))  # DOCUMENT.md field
    cheque_number = Column(String(50))  # DOCUMENT.md field
    cpo_number = Column(String(50))  # DOCUMENT.md field
    document_number = Column(String(100))  # DOCUMENT.md field
    collector_name = Column(String(100))  # DOCUMENT.md field
    payment_service_provider = Column(String(100))  # DOCUMENT.md field
    other_payment_service_provider_name = Column(String(255))  # DOCUMENT.md field
    account_number = Column(String(50))  # DOCUMENT.md field
    transaction_number = Column(String(100))  # DOCUMENT.md field
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class SalesReceiptInvoice(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    receipt_id = Column(UUID(as_uuid=True), ForeignKey('salesreceipt.id', ondelete='CASCADE'))
    invoice_irn = Column(String(255), nullable=False)
    payment_coverage = Column(String(50), default='PARTIAL')
    invoice_paid_amount = Column(Numeric(18,2), default=0)
    discount_amount = Column(Numeric(18,2), default=0)
    remaining_amount = Column(Numeric(18,2), default=0)
    total_amount = Column(Numeric(18,2), default=0)
