from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from decimal import Decimal
from datetime import datetime

class SalesReceiptCreate(BaseModel):
    receipt_number: str
    receipt_type: Optional[str] = 'Sales Receipt'
    reason: Optional[str] = None
    receipt_date: Optional[datetime] = None
    manual_receipt_number: Optional[str] = None
    source_system_type: Optional[str] = None
    source_system_number: Optional[str] = None
    currency: str = 'ETB'
    exchange_rate: Decimal = Decimal('1')
    collected_amount: Decimal
    seller_tin: Optional[str] = None
    invoice_id: Optional[UUID] = None
    payment_mode: Optional[str] = None
    cheque_number: Optional[str] = None
    cpo_number: Optional[str] = None
    document_number: Optional[str] = None
    collector_name: Optional[str] = None
    payment_service_provider: Optional[str] = None
    other_payment_service_provider_name: Optional[str] = None
    account_number: Optional[str] = None
    transaction_number: Optional[str] = None

class SalesReceiptRead(BaseModel):
    id: UUID
    receipt_number: str
    receipt_type: Optional[str] = None
    reason: Optional[str] = None
    receipt_date: Optional[datetime] = None
    manual_receipt_number: Optional[str] = None
    currency: str = 'ETB'
    collected_amount: Decimal
    seller_tin: Optional[str] = None
    invoice_id: Optional[UUID] = None
    payment_mode: Optional[str] = None
    cheque_number: Optional[str] = None
    cpo_number: Optional[str] = None
    collector_name: Optional[str] = None
    payment_service_provider: Optional[str] = None
    transaction_number: Optional[str] = None
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
