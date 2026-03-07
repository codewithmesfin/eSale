from pydantic import BaseModel, EmailStr
from uuid import UUID
from typing import Optional
from datetime import datetime

class TenantCreate(BaseModel):
    name: str
    legal_name: Optional[str] = None
    email: Optional[EmailStr] = None

class TenantRead(BaseModel):
    id: UUID
    name: str
    legal_name: Optional[str] = None
    email: Optional[EmailStr] = None
    created_at: Optional[datetime] = None
    class Config:
        from_attributes = True
