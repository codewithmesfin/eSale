from sqlalchemy import Column, String, Text, DateTime, ForeignKey, Numeric, Boolean
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.sql import func
from app.db.models.base import Base

class WithholdingReceipt(Base):
    id = Column(UUID(as_uuid=True), primary_key=True)
    tenant_id = Column(UUID(as_uuid=True), ForeignKey('tenant.id', ondelete='CASCADE'))
    receipt_number = Column(String(100), unique=True, nullable=False)
    customer_id = Column(UUID(as_uuid=True), ForeignKey('party.id', ondelete='RESTRICT'))
    invoice_id = Column(UUID(as_uuid=True), ForeignKey('invoice.id', ondelete='SET NULL'))
    amount = Column(Numeric(18,2), nullable=False)
    tax_code = Column(String(50))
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
