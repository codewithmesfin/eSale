from uuid import UUID
from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.inventory import InventoryLedger

async def post_inventory_movement(
    db: AsyncSession, 
    *, 
    tenant_id: UUID, 
    item_variant_id: UUID = None,
    item_id: UUID = None,
    warehouse_id: UUID, 
    qty_change: Decimal = Decimal('0'),
    unit_cost: Decimal = Decimal('0'), 
    reference_type: str = None, 
    reference_id: UUID = None,
    source_warehouse_id: UUID = None,
    user_id: UUID = None,
    company_id: UUID = None
):
    """Post inventory movement to stock ledger - DOCUMENT.md stock_ledger"""
    entry = InventoryLedger(
        tenant_id=tenant_id,
        company_id=company_id,
        item_variant_id=item_variant_id,
        item_id=item_id,
        warehouse_id=warehouse_id,
        qty_change=qty_change,
        unit_cost=unit_cost,
        reference_type=reference_type,
        reference_id=reference_id,
        source_warehouse_id=source_warehouse_id,
        created_by=user_id
    )
    db.add(entry)
    await db.commit()
    return entry
