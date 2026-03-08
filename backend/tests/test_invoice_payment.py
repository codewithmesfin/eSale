import pytest
from uuid import uuid4
from sqlalchemy import insert
from app.db.models.party import Party
from app.db.models.item import Item

@pytest.mark.anyio
async def test_invoice_and_payment_flow_with_idempotency(client, db_session):
    # Seed a customer party
    customer_id = uuid4()
    await db_session.execute(insert(Party).values({
        Party.id.key: customer_id,
        Party.tenant_id.key: None,
        Party.type.key: 'customer',
        Party.legal_name.key: 'Test Customer',
        Party.status.key: True,
    }))
    # Seed an item
    item_id = uuid4()
    await db_session.execute(insert(Item).values({
        Item.id.key: item_id,
        Item.tenant_id.key: None,
        Item.type.key: 'product',
        Item.item_code.key: f"SKU-{uuid4().hex[:6]}",
        Item.name.key: 'Widget',
        Item.status.key: True,
    }))
    await db_session.commit()

    # Create invoice with idempotency key
    idem = f"k-{uuid4().hex[:6]}"
    payload = {
        "customer_id": str(customer_id),
        "currency": "ETB",
        "items": [
            {"item_id": str(item_id), "quantity": "2", "unit_price": "100.00", "discount": "0"}
        ]
    }
    r = await client.post('/api/v1/invoices/', json=payload, headers={"X-Idempotency-Key": idem})
    assert r.status_code == 200
    # Duplicate should 409
    r = await client.post('/api/v1/invoices/', json=payload, headers={"X-Idempotency-Key": idem})
    assert r.status_code == 409

    # Payment with idempotency
    idem2 = f"k-{uuid4().hex[:6]}"
    r = await client.post('/api/v1/payments/', json={"customer_id": str(customer_id), "amount": "50.00", "currency": "ETB"}, headers={"X-Idempotency-Key": idem2})
    assert r.status_code == 200
    r = await client.post('/api/v1/payments/', json={"customer_id": str(customer_id), "amount": "50.00", "currency": "ETB"}, headers={"X-Idempotency-Key": idem2})
    assert r.status_code == 409
