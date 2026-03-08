from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import List

from app.db.session import get_db
from app.db.models.company import Company
from app.db.models.user import User
from app.schemas.company import CompanyCreate, CompanyUpdate, CompanyRead
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=CompanyRead)
async def create_company(
    payload: CompanyCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new company/branch (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    company = Company(
        id=uuid4(),
        tenant_id=tenant_id,
        name=payload.name,
        legal_name=payload.legal_name,
        tin=payload.tin,
        vat_number=payload.vat_number,
        is_main_company=payload.is_main_company,
        address=payload.address,
        phone=payload.phone,
        email=payload.email
    )
    db.add(company)
    await db.commit()
    await db.refresh(company)
    return company


@router.get('/', response_model=List[CompanyRead])
async def list_companies(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all companies (READ LIST)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    stmt = select(Company)
    if tenant_id:
        stmt = stmt.where(Company.tenant_id == tenant_id)
    stmt = stmt.offset(skip).limit(limit)
    
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{company_id}', response_model=CompanyRead)
async def get_company(
    company_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific company by ID (READ ONE)"""
    stmt = select(Company).where(Company.id == company_id)
    res = await db.execute(stmt)
    company = res.scalar_one_or_none()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    return company


@router.put('/{company_id}', response_model=CompanyRead)
async def update_company(
    company_id: uuid4,
    payload: CompanyUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a company (UPDATE)"""
    stmt = select(Company).where(Company.id == company_id)
    res = await db.execute(stmt)
    company = res.scalar_one_or_none()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(company, field, value)
    
    await db.commit()
    await db.refresh(company)
    return company


@router.delete('/{company_id}')
async def delete_company(
    company_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a company (DELETE)"""
    stmt = select(Company).where(Company.id == company_id)
    res = await db.execute(stmt)
    company = res.scalar_one_or_none()
    if not company:
        raise HTTPException(status_code=404, detail="Company not found")
    
    await db.delete(company)
    await db.commit()
    return {"message": "Company deleted successfully"}
