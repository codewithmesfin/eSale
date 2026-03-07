from pydantic import BaseModel
from uuid import UUID
from datetime import datetime

class Message(BaseModel):
    message: str

class IDModel(BaseModel):
    id: UUID

class TenantScoped(BaseModel):
    tenant_id: UUID
