from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class WarehouseCreate(BaseModel):
    name: str
    code: Optional[str] = None
    location: Optional[str] = None

class WarehouseRead(BaseModel):
    id: UUID
    name: str
    code: Optional[str] = None
    location: Optional[str] = None
    class Config:
        from_attributes = True
