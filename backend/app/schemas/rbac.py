from pydantic import BaseModel
from typing import Optional
from uuid import UUID

class RoleCreate(BaseModel):
    name: str
    description: Optional[str] = None

class RoleRead(BaseModel):
    id: UUID
    name: str
    description: Optional[str] = None
    class Config:
        from_attributes = True

class PermissionCreate(BaseModel):
    resource: str
    action: str
    description: Optional[str] = None

class PermissionRead(BaseModel):
    id: UUID
    resource: str
    action: str
    description: Optional[str] = None
    class Config:
        from_attributes = True
