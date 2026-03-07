from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID
from decimal import Decimal

class PaymentCreate(BaseModel):
    customer_id: Optional[UUID] = None
    amount: Decimal = Field(gt=0)
    currency: str = 'ETB'
    payment_method_id: Optional[UUID] = None

class PaymentRead(BaseModel):
    id: UUID
    customer_id: Optional[UUID] = None
    amount: Decimal
    currency: str
    payment_method_id: Optional[UUID] = None
    class Config:
        from_attributes = True
