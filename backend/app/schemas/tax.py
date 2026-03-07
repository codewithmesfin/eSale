from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from decimal import Decimal

class TaxCodeCreate(BaseModel):
    code: str
    description: Optional[str] = None
    rate: Decimal
    tax_type: str

class TaxCodeRead(BaseModel):
    id: UUID
    code: str
    description: Optional[str] = None
    rate: Decimal
    tax_type: str
    class Config:
        from_attributes = True
