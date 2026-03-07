from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID
from datetime import datetime

class CompanyCreate(BaseModel):
    name: str
    legal_name: Optional[str] = None
    tin: Optional[str] = None
    vat_number: Optional[str] = None
    is_main_company: bool = True
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class CompanyUpdate(BaseModel):
    name: Optional[str] = None
    legal_name: Optional[str] = None
    tin: Optional[str] = None
    vat_number: Optional[str] = None
    is_main_company: Optional[bool] = None
    is_active: Optional[bool] = None
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[EmailStr] = None

class CompanyRead(BaseModel):
    id: UUID
    name: str
    legal_name: Optional[str] = None
    tin: Optional[str] = None
    vat_number: Optional[str] = None
    is_main_company: bool = True
    is_active: bool = True
    address: Optional[str] = None
    phone: Optional[str] = None
    email: Optional[str] = None
    created_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True
