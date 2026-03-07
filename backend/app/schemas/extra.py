from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID
from decimal import Decimal
from datetime import datetime

# Discounts
class DiscountCreate(BaseModel):
    name: str
    type: str
    level: str
    value: Decimal = Field(ge=0)
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    usage_limit: Optional[int] = None

class DiscountRead(BaseModel):
    id: UUID
    name: str
    type: str
    level: str
    value: Decimal
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    usage_limit: Optional[int] = None
    created_at: Optional[datetime] = None
    class Config:
        from_attributes = True

class DiscountApplicationCreate(BaseModel):
    discount_id: UUID
    invoice_id: Optional[UUID] = None
    order_item_id: Optional[UUID] = None
    applied_value: Decimal = Field(ge=0)

class DiscountApplicationRead(BaseModel):
    id: UUID
    discount_id: UUID
    invoice_id: Optional[UUID] = None
    order_item_id: Optional[UUID] = None
    applied_value: Decimal
    created_at: Optional[datetime] = None
    class Config:
        from_attributes = True

# BOM / Recipes
class BOMItemCreate(BaseModel):
    ingredient_item_id: UUID
    quantity: Decimal = Field(gt=0)
    unit: str

class BillOfMaterialsCreate(BaseModel):
    item_id: UUID
    name: Optional[str] = None
    items: List[BOMItemCreate] = []

class BOMItemRead(BOMItemCreate):
    id: UUID
    class Config:
        from_attributes = True

class BillOfMaterialsRead(BaseModel):
    id: UUID
    item_id: UUID
    name: Optional[str] = None
    created_at: Optional[datetime] = None
    class Config:
        from_attributes = True

# Restaurant features
class RestaurantTableCreate(BaseModel):
    name: str
    seats: Optional[int] = None

class RestaurantTableRead(BaseModel):
    id: UUID
    name: str
    seats: Optional[int] = None
    class Config:
        from_attributes = True

class WaiterAssignmentCreate(BaseModel):
    shift_id: UUID
    waiter_id: UUID
    table_id: UUID

class WaiterAssignmentRead(BaseModel):
    id: UUID
    shift_id: UUID
    waiter_id: UUID
    table_id: UUID
    class Config:
        from_attributes = True
