from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import List

from app.db.session import get_db
from app.db.models.user import User
from app.api.deps import get_current_user
from app.db.models.extra_docs import Discount, DiscountApplication, BillOfMaterials, BOMItem, RestaurantTable, WaiterAssignment
from app.schemas.extra import (
    DiscountCreate, DiscountRead,
    DiscountApplicationCreate, DiscountApplicationRead,
    BillOfMaterialsCreate, BillOfMaterialsRead, BOMItemCreate, BOMItemRead,
    RestaurantTableCreate, RestaurantTableRead,
    WaiterAssignmentCreate, WaiterAssignmentRead,
)

router = APIRouter()

# Discounts
@router.post('/discounts', response_model=DiscountRead)
async def create_discount(payload: DiscountCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    tenant_id = getattr(current_user, 'tenant_id', None)
    rec = Discount(
        id=uuid4(), tenant_id=tenant_id,
        name=payload.name, type=payload.type, level=payload.level,
        value=payload.value, start_date=payload.start_date, end_date=payload.end_date,
        usage_limit=payload.usage_limit,
    )
    db.add(rec)
    await db.commit()
    await db.refresh(rec)
    return rec

@router.get('/discounts', response_model=List[DiscountRead])
async def list_discounts(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    stmt = select(Discount).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())

# Discount applications
@router.post('/discount-applications', response_model=DiscountApplicationRead)
async def create_discount_application(payload: DiscountApplicationCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    rec = DiscountApplication(
        id=uuid4(),
        discount_id=payload.discount_id,
        invoice_id=payload.invoice_id,
        order_item_id=payload.order_item_id,
        applied_value=payload.applied_value,
    )
    db.add(rec)
    await db.commit()
    await db.refresh(rec)
    return rec

@router.get('/discount-applications', response_model=List[DiscountApplicationRead])
async def list_discount_applications(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    stmt = select(DiscountApplication).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())

# BOMs
@router.post('/boms', response_model=BillOfMaterialsRead)
async def create_bom(payload: BillOfMaterialsCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    tenant_id = getattr(current_user, 'tenant_id', None)
    bom = BillOfMaterials(id=uuid4(), tenant_id=tenant_id, item_id=payload.item_id, name=payload.name)
    db.add(bom)
    await db.flush()
    for i, it in enumerate(payload.items, start=1):
        db.add(BOMItem(id=uuid4(), bom_id=bom.id, ingredient_item_id=it.ingredient_item_id, quantity=it.quantity, unit=it.unit))
    await db.commit()
    await db.refresh(bom)
    return bom

@router.get('/boms', response_model=List[BillOfMaterialsRead])
async def list_boms(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    stmt = select(BillOfMaterials).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())

@router.get('/boms/{bom_id}', response_model=BillOfMaterialsRead)
async def get_bom(bom_id: uuid4, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    stmt = select(BillOfMaterials).where(BillOfMaterials.id == bom_id)
    res = await db.execute(stmt)
    bom = res.scalar_one_or_none()
    if not bom:
        raise HTTPException(status_code=404, detail='BOM not found')
    return bom

@router.get('/boms/{bom_id}/items', response_model=List[BOMItemRead])
async def list_bom_items(bom_id: uuid4, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    stmt = select(BOMItem).where(BOMItem.bom_id == bom_id)
    res = await db.execute(stmt)
    return list(res.scalars().all())

# Restaurant Tables
@router.post('/restaurant/tables', response_model=RestaurantTableRead)
async def create_restaurant_table(payload: RestaurantTableCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    tenant_id = getattr(current_user, 'tenant_id', None)
    table = RestaurantTable(id=uuid4(), tenant_id=tenant_id, name=payload.name, seats=payload.seats)
    db.add(table)
    await db.commit()
    await db.refresh(table)
    return table

@router.get('/restaurant/tables', response_model=List[RestaurantTableRead])
async def list_restaurant_tables(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    stmt = select(RestaurantTable).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())

# Waiter assignments
@router.post('/restaurant/waiter-assignments', response_model=WaiterAssignmentRead)
async def create_waiter_assignment(payload: WaiterAssignmentCreate, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    tenant_id = getattr(current_user, 'tenant_id', None)
    rec = WaiterAssignment(id=uuid4(), tenant_id=tenant_id, shift_id=payload.shift_id, waiter_id=payload.waiter_id, table_id=payload.table_id)
    db.add(rec)
    await db.commit()
    await db.refresh(rec)
    return rec

@router.get('/restaurant/waiter-assignments', response_model=List[WaiterAssignmentRead])
async def list_waiter_assignments(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db), current_user: User = Depends(get_current_user)):
    stmt = select(WaiterAssignment).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())
