from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from uuid import uuid4
from typing import List
from datetime import datetime

from app.db.session import get_db
from app.db.models.pos import Order, OrderItem
from app.db.models.user import User
from app.schemas.pos import (
    OrderCreate, OrderUpdate, OrderResponse, OrderItemCreate, OrderItemResponse
)
from app.api.deps import get_current_user

router = APIRouter()


@router.post('/', response_model=OrderResponse)
async def create_order(
    payload: OrderCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Create a new order with items"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    order = Order(
        id=uuid4(),
        tenant_id=tenant_id,
        order_number=payload.order_number,
        customer_id=payload.customer_id,
        status=payload.status,
        expected_delivery_date=payload.expected_delivery_date,
        subtotal=payload.subtotal,
        discount_total=payload.discount_total,
        tax_total=payload.tax_total,
        grand_total=payload.grand_total,
        notes=payload.notes,
        created_by=current_user.id
    )
    db.add(order)
    
    # Add order items
    for item_data in payload.items:
        order_item = OrderItem(
            id=uuid4(),
            tenant_id=tenant_id,
            order_id=order.id,
            item_id=item_data.item_id,
            item_variant_id=item_data.item_variant_id,
            line_number=item_data.line_number,
            product_description=item_data.product_description,
            quantity=item_data.quantity,
            unit=item_data.unit,
            unit_price=item_data.unit_price,
            discount=item_data.discount,
            tax_code=item_data.tax_code,
            tax_amount=item_data.tax_amount,
            total_line_amount=item_data.total_line_amount
        )
        db.add(order_item)
    
    await db.commit()
    await db.refresh(order)
    return order


@router.get('/', response_model=List[OrderResponse])
async def list_orders(
    skip: int = 0,
    limit: int = 100,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List all orders"""
    stmt = select(Order).offset(skip).limit(limit)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.get('/{order_id}', response_model=OrderResponse)
async def get_order(
    order_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Get a specific order"""
    stmt = select(Order).where(Order.id == order_id)
    res = await db.execute(stmt)
    order = res.scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order


@router.put('/{order_id}', response_model=OrderResponse)
async def update_order(
    order_id: uuid4,
    payload: OrderUpdate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Update an order"""
    stmt = select(Order).where(Order.id == order_id)
    res = await db.execute(stmt)
    order = res.scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    update_data = payload.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(order, field, value)
    
    order.updated_at = datetime.utcnow()
    await db.commit()
    await db.refresh(order)
    return order


@router.delete('/{order_id}')
async def delete_order(
    order_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Delete an order"""
    stmt = select(Order).where(Order.id == order_id)
    res = await db.execute(stmt)
    order = res.scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    await db.delete(order)
    await db.commit()
    return {"message": "Order deleted successfully"}


# Order Items endpoints
@router.get('/{order_id}/items', response_model=List[OrderItemResponse])
async def list_order_items(
    order_id: uuid4,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """List items for a specific order"""
    stmt = select(OrderItem).where(OrderItem.order_id == order_id)
    res = await db.execute(stmt)
    return list(res.scalars().all())


@router.post('/{order_id}/items', response_model=OrderItemResponse)
async def add_order_item(
    order_id: uuid4,
    payload: OrderItemCreate,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Add an item to an order"""
    tenant_id = current_user.tenant_id if hasattr(current_user, 'tenant_id') and current_user.tenant_id else None
    
    # Verify order exists
    stmt = select(Order).where(Order.id == order_id)
    res = await db.execute(stmt)
    order = res.scalar_one_or_none()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    
    order_item = OrderItem(
        id=uuid4(),
        tenant_id=tenant_id,
        order_id=order_id,
        item_id=payload.item_id,
        item_variant_id=payload.item_variant_id,
        line_number=payload.line_number,
        product_description=payload.product_description,
        quantity=payload.quantity,
        unit=payload.unit,
        unit_price=payload.unit_price,
        discount=payload.discount,
        tax_code=payload.tax_code,
        tax_amount=payload.tax_amount,
        total_line_amount=payload.total_line_amount
    )
    db.add(order_item)
    await db.commit()
    await db.refresh(order_item)
    return order_item
