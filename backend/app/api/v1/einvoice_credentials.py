from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from pydantic import BaseModel
from typing import Optional

from app.db.session import get_db
from app.db.models.credentials import EInvoiceCredential

router = APIRouter()


class EInvoiceCredentialCreate(BaseModel):
    client_id: str
    client_secret: str
    api_key: str
    tin: str
    vat_number: Optional[str] = None
    environment: Optional[str] = "sandbox"
    base_url: Optional[str] = None
    token_endpoint: Optional[str] = None

@router.post('/', response_model=dict)
async def create_einvoice_credential(payload: EInvoiceCredentialCreate, db: AsyncSession = Depends(get_db)):
    rec = EInvoiceCredential(
        id=uuid4(),
        tenant_id=None,
        client_id=payload.client_id,
        client_secret=payload.client_secret,
        api_key=payload.api_key,
        tin=payload.tin,
        vat_number=payload.vat_number,
        environment=payload.environment,
        base_url=payload.base_url,
        token_endpoint=payload.token_endpoint,
    )
    db.add(rec)
    await db.commit()
    await db.refresh(rec)
    return {"id": str(rec.id), "client_id": rec.client_id, "tin": rec.tin}

@router.get('/', response_model=list[dict])
async def list_einvoice_credentials(db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(EInvoiceCredential))
    return [{"id": str(r.id), "client_id": r.client_id, "tin": r.tin} for r in res.scalars()]
