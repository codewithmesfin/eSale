from uuid import uuid4
from decimal import Decimal
from sqlalchemy.ext.asyncio import AsyncSession
from app.db.models.inventory import InventoryLedger

async def post_inventory_movement(db: AsyncSession, *, tenant_id, item_id, warehouse_id, qty_in: Decimal = Decimal('0'), qty_out: Decimal = Decimal('0'), unit_cost: Decimal = Decimal('0'), reference_type: str = None, reference_id = None, user_id=None):
    entry = InventoryLedger(
        id=uuid4(), tenant_id=tenant_id, item_id=item_id, warehouse_id=warehouse_id,
        transaction_type='ADJUST', reference_type=reference_type, reference_id=reference_id,
        quantity_in=qty_in, quantity_out=qty_out, unit_cost=unit_cost, balance_after=Decimal('0'), created_by=user_id
    )
    db.add(entry)
    await db.commit()
    return entry
