from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from decimal import Decimal

class SalesReceiptCreate(BaseModel):
    receipt_number: str
    collected_amount: Decimal

class SalesReceiptRead(BaseModel):
    id: UUID
    receipt_number: str
    collected_amount: Decimal
    class Config:
        from_attributes = True
