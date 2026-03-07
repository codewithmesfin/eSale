from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import List

from app.db.session import get_db
from app.db.models.warehouse import Warehouse
from app.db.models.user import User
from app.schemas.warehouse import WarehouseCreate, WarehouseRead
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=WarehouseRead)
async def create_warehouse(
    payload: WarehouseCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new warehouse (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    wh = Warehouse(
        id=uuid4(),
        tenant_id=tenant_id,
        name=payload.name,
        code=payload.code,
        location=payload.location
    )
    db.add(wh)
    await db.commit()
    await db.refresh(wh)
    return wh


@router.get('/', response_model=List[WarehouseRead])
async def list_warehouses(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all warehouses (READ LIST)"""
    stmt = select(Warehouse).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{warehouse_id}', response_model=WarehouseRead)
async def get_warehouse(
    warehouse_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific warehouse by ID (READ ONE)"""
    stmt = select(Warehouse).where(Warehouse.id == warehouse_id)
    res = await db.execute(stmt)
    wh = res.scalar_one_or_none()
    if not wh:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    return wh


@router.put('/{warehouse_id}', response_model=WarehouseRead)
async def update_warehouse(
    warehouse_id: uuid4,
    payload: WarehouseCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update a warehouse (UPDATE)"""
    stmt = select(Warehouse).where(Warehouse.id == warehouse_id)
    res = await db.execute(stmt)
    wh = res.scalar_one_or_none()
    if not wh:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    
    wh.name = payload.name
    wh.code = payload.code
    wh.location = payload.location
    
    await db.commit()
    await db.refresh(wh)
    return wh


@router.delete('/{warehouse_id}')
async def delete_warehouse(
    warehouse_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete a warehouse (DELETE)"""
    stmt = select(Warehouse).where(Warehouse.id == warehouse_id)
    res = await db.execute(stmt)
    wh = res.scalar_one_or_none()
    if not wh:
        raise HTTPException(status_code=404, detail="Warehouse not found")
    
    await db.delete(wh)
    await db.commit()
    return {"message": "Warehouse deleted successfully"}
