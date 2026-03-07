from sqlalchemy import Column, String, Boolean, Text, DateTime, ForeignKey, Numeric, CheckConstraint
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class PaymentMethod(Base):
    """Payment Method - DOCUMENT.md payment_methods table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))  # DOCUMENT.md field
    name = Column(String(100), nullable=False)
    type = Column(String(50))
    provider = Column(String(100))
    account_number = Column(String(50))
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    __table_args__ = (
        CheckConstraint("type in ('cash','bank','mobile','card','pos')", name='ck_paymentmethod_type'),
    )

class Payment(Base):
    """Payment - DOCUMENT.md payments table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    company_id = Column(UUID(as_uuid=True), ForeignKey('company.id'))
    customer_id = Column(UUID(as_uuid=True), ForeignKey('party.id', ondelete='RESTRICT'))
    payment_date = Column(DateTime(timezone=True), server_default=func.now())
    amount = Column(Numeric(18,2), nullable=False)
    currency = Column(String(10), default='ETB')
    exchange_rate = Column(Numeric(18,6), default=1)
    payment_method_id = Column(UUID(as_uuid=True), ForeignKey('paymentmethod.id'))
    reference_number = Column(String(255))
    status = Column(String(20), default='posted')
    created_by = Column(UUID(as_uuid=True), ForeignKey('user.id'))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class InvoicePayment(Base):
    """Invoice Payment - DOCUMENT.md invoice_payments table"""
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='CASCADE'))
    payment_id = Column(UUID(as_uuid=True), ForeignKey('payment.id', ondelete='CASCADE'))
    amount_applied = Column(Numeric(18,2), nullable=False)
    coverage_type = Column(String(50), default='FULL')
    remaining_amount = Column(Numeric(18,2), default=0)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
