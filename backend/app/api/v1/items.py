from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import UUID, uuid4
from typing import List
from datetime import datetime

from app.db.session import get_db
from app.db.models.item import Item
from app.db.models.industry_ext import Ingredient
from app.db.models.user import User
from app.schemas.item import ItemCreate, ItemRead, IngredientCreate, IngredientRead
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=ItemRead)
async def create_item(
    payload: ItemCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new item (CREATE)"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    item = Item(
        id=uuid4(),
        tenant_id=tenant_id,
        type=payload.type,
        item_code=payload.item_code,
        name=payload.name,
        description=payload.description,
        unit=payload.unit,
        default_price=payload.default_price
    )
    db.add(item)
    await db.commit()
    await db.refresh(item)
    return item


@router.get('/', response_model=List[ItemRead])
async def list_items(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all items (READ LIST)"""
    stmt = select(Item).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{item_id}', response_model=ItemRead)
async def get_item(
    item_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific item by ID (READ ONE)"""
    stmt = select(Item).where(Item.id == item_id)
    res = await db.execute(stmt)
    item = res.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item


@router.put('/{item_id}', response_model=ItemRead)
async def update_item(
    item_id: UUID,
    payload: ItemCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update an item (UPDATE)"""
    stmt = select(Item).where(Item.id == item_id)
    res = await db.execute(stmt)
    item = res.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    item.type = payload.type
    item.item_code = payload.item_code
    item.name = payload.name
    item.description = payload.description
    item.unit = payload.unit
    item.default_price = payload.default_price
    
    await db.commit()
    await db.refresh(item)
    return item


@router.delete('/{item_id}')
async def delete_item(
    item_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete an item (DELETE)"""
    stmt = select(Item).where(Item.id == item_id)
    res = await db.execute(stmt)
    item = res.scalar_one_or_none()
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    
    await db.delete(item)
    await db.commit()
    return {"message": "Item deleted successfully"}


@router.post('/{item_id}/ingredients', response_model=IngredientRead)
async def add_ingredient(
    item_id: UUID,
    payload: IngredientCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Add an ingredient or BOM component to an item"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None

    ingredient = Ingredient(
        id=uuid4(),
        tenant_id=tenant_id,
        parent_item_id=item_id,
        component_item_id=payload.component_item_id,
        quantity=payload.quantity,
        unit=payload.unit,
        configuration_name=payload.configuration_name
    )
    db.add(ingredient)
    await db.commit()
    await db.refresh(ingredient)
    return ingredient

@router.get('/{item_id}/ingredients', response_model=List[IngredientRead])
async def list_ingredients(
    item_id: UUID,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List ingredients/BOM components for an item"""
    stmt = select(Ingredient).where(Ingredient.parent_item_id == item_id)
    res = await db.execute(stmt)
    return list(res.scalars().all())
