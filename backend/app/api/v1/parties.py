from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from pydantic import BaseModel
from typing import Optional, List

from app.db.session import get_db
from app.db.models.party import Party
from app.db.models.user import User
from app.api.deps import get_current_user

router = APIRouter()


class PartyCreate(BaseModel):
    legal_name: str
    type: str = 'customer'
    tin: Optional[str] = None
    vat_number: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None


class PartyUpdate(BaseModel):
    legal_name: Optional[str] = None
    type: Optional[str] = None
    tin: Optional[str] = None
    vat_number: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    status: Optional[bool] = None


class PartyResponse(BaseModel):
    id: str
    type: str
    legal_name: str
    tin: Optional[str] = None
    vat_number: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    status: bool = True

    class Config:
        from_attributes = True


@router.post('/', response_model=PartyResponse)
async def create_party(
    payload: PartyCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new party (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    p = Party(
        id=uuid4(),
        tenant_id=tenant_id,
        type=payload.type,
        legal_name=payload.legal_name,
        status=True,
        tin=payload.tin,
        vat_number=payload.vat_number,
        email=payload.email,
        phone=payload.phone,
        address=payload.address
    )
    db.add(p)
    await db.commit()
    await db.refresh(p)
    return PartyResponse(
        id=str(p.id),
        type=p.type,
        legal_name=p.legal_name,
        tin=p.tin,
        vat_number=p.vat_number,
        email=p.email,
        phone=p.phone,
        address=p.address,
        status=p.status
    )


@router.get('/', response_model=List[PartyResponse])
async def list_parties(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all parties (READ LIST)"""
    stmt = select(Party).offset(skip).limit(limit)
    res = await db.execute(stmt)
    parties = res.scalars().all()
    return [
        PartyResponse(
            id=str(p.id),
            type=p.type,
            legal_name=p.legal_name,
            tin=p.tin,
            vat_number=p.vat_number,
            email=p.email,
            phone=p.phone,
            address=p.address,
            status=p.status
        )
        for p in parties
    ]


@router.get('/{party_id}', response_model=PartyResponse)
async def get_party(
    party_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific party by ID (READ ONE)"""
    stmt = select(Party).where(Party.id == party_id)
    res = await db.execute(stmt)
    p = res.scalar_one_or_none()
    if not p:
        raise HTTPException(status_code=404, detail="Party not found")
    return PartyResponse(
        id=str(p.id),
        type=p.type,
        legal_name=p.legal_name,
        tin=p.tin,
        vat_number=p.vat_number,
        email=p.email,
        phone=p.phone,
        address=p.address,
        status=p.status
    )


@router.put('/{party_id}', response_model=PartyResponse)
async def update_party(
    party_id: uuid4,
    payload: PartyUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a party (UPDATE)"""
    stmt = select(Party).where(Party.id == party_id)
    res = await db.execute(stmt)
    p = res.scalar_one_or_none()
    if not p:
        raise HTTPException(status_code=404, detail="Party not found")
    
    if payload.legal_name is not None:
        p.legal_name = payload.legal_name
    if payload.type is not None:
        p.type = payload.type
    if payload.tin is not None:
        p.tin = payload.tin
    if payload.vat_number is not None:
        p.vat_number = payload.vat_number
    if payload.email is not None:
        p.email = payload.email
    if payload.phone is not None:
        p.phone = payload.phone
    if payload.address is not None:
        p.address = payload.address
    if payload.status is not None:
        p.status = payload.status
    
    await db.commit()
    await db.refresh(p)
    return PartyResponse(
        id=str(p.id),
        type=p.type,
        legal_name=p.legal_name,
        tin=p.tin,
        vat_number=p.vat_number,
        email=p.email,
        phone=p.phone,
        address=p.address,
        status=p.status
    )


@router.delete('/{party_id}')
async def delete_party(
    party_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a party (DELETE)"""
    stmt = select(Party).where(Party.id == party_id)
    res = await db.execute(stmt)
    p = res.scalar_one_or_none()
    if not p:
        raise HTTPException(status_code=404, detail="Party not found")
    
    await db.delete(p)
    await db.commit()
    return {"message": "Party deleted successfully"}
