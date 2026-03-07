from pydantic import BaseModel
from typing import Optional
from uuid import UUID
from decimal import Decimal

class ItemCreate(BaseModel):
    type: str
    item_code: str
    name: str
    description: Optional[str] = None
    unit: Optional[str] = None
    default_price: Optional[Decimal] = Decimal('0')

class ItemRead(BaseModel):
    id: UUID
    type: str
    item_code: str
    name: str
    unit: Optional[str] = None
    class Config:
        from_attributes = True
