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

class IngredientBase(BaseModel):
    component_item_id: UUID
    quantity: Decimal
    unit: Optional[str] = None
    configuration_name: str = 'Bill of Materials'

class IngredientCreate(IngredientBase):
    pass

class IngredientRead(IngredientBase):
    id: UUID
    parent_item_id: UUID
    class Config:
        from_attributes = True

class ItemRead(BaseModel):
    id: UUID
    type: str
    item_code: str
    name: str
    unit: Optional[str] = None
    class Config:
        from_attributes = True
