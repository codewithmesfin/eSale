from pydantic import BaseModel
from typing import Optional, List
from uuid import UUID
from decimal import Decimal
from datetime import datetime

class InvoiceItemCreate(BaseModel):
    item_id: UUID
    quantity: Decimal
    unit_price: Decimal
    discount: Optional[Decimal] = Decimal('0')

class InvoiceCreate(BaseModel):
    customer_id: UUID
    currency: Optional[str] = 'ETB'
    items: List[InvoiceItemCreate]

class InvoiceRead(BaseModel):
    id: UUID
    invoice_number: str
    status: str
    grand_total: Decimal
    created_at: Optional[datetime]
    class Config:
        from_attributes = True
