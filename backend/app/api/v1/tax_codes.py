from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import List

from app.db.session import get_db
from app.db.models.tax import TaxCode
from app.db.models.user import User
from app.schemas.tax import TaxCodeCreate, TaxCodeRead
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=TaxCodeRead)
async def create_tax_code(
    payload: TaxCodeCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new tax code (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    tc = TaxCode(
        id=uuid4(),
        tenant_id=tenant_id,
        code=payload.code,
        description=payload.description,
        rate=payload.rate,
        tax_type=payload.tax_type
    )
    db.add(tc)
    await db.commit()
    await db.refresh(tc)
    return tc


@router.get('/', response_model=List[TaxCodeRead])
async def list_tax_codes(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all tax codes (READ LIST)"""
    stmt = select(TaxCode).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{tax_code_id}', response_model=TaxCodeRead)
async def get_tax_code(
    tax_code_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific tax code by ID (READ ONE)"""
    stmt = select(TaxCode).where(TaxCode.id == tax_code_id)
    res = await db.execute(stmt)
    tc = res.scalar_one_or_none()
    if not tc:
        raise HTTPException(status_code=404, detail="Tax code not found")
    return tc


@router.put('/{tax_code_id}', response_model=TaxCodeRead)
async def update_tax_code(
    tax_code_id: uuid4,
    payload: TaxCodeCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a tax code (UPDATE)"""
    stmt = select(TaxCode).where(TaxCode.id == tax_code_id)
    res = await db.execute(stmt)
    tc = res.scalar_one_or_none()
    if not tc:
        raise HTTPException(status_code=404, detail="Tax code not found")
    
    tc.code = payload.code
    tc.description = payload.description
    tc.rate = payload.rate
    tc.tax_type = payload.tax_type
    
    await db.commit()
    await db.refresh(tc)
    return tc


@router.delete('/{tax_code_id}')
async def delete_tax_code(
    tax_code_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a tax code (DELETE)"""
    stmt = select(TaxCode).where(TaxCode.id == tax_code_id)
    res = await db.execute(stmt)
    tc = res.scalar_one_or_none()
    if not tc:
        raise HTTPException(status_code=404, detail="Tax code not found")
    
    await db.delete(tc)
    await db.commit()
    return {"message": "Tax code deleted successfully"}
