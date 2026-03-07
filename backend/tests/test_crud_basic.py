import pytest
from uuid import uuid4

@pytest.mark.anyio
async def test_items_warehouses_taxcodes_crud(client):
    # Create item
    sku = f"SKU-{uuid4().hex[:6]}"
    r = await client.post('/api/v1/items/', json={"type": "product", "item_code": sku, "name": "Widget"})
    assert r.status_code == 200
    item_id = r.json()["id"]
    # List items
    r = await client.get('/api/v1/items/')
    assert r.status_code == 200
    assert any(i["id"] == item_id for i in r.json())

    # Create warehouse
    code = f"W-{uuid4().hex[:4]}"
    r = await client.post('/api/v1/warehouses/', json={"name": "Main", "code": code})
    assert r.status_code == 200
    wh_id = r.json()["id"]
    # List warehouses
    r = await client.get('/api/v1/warehouses/')
    assert r.status_code == 200
    assert any(w["id"] == wh_id for w in r.json())

    # Create tax code
    tcode = f"VAT{uuid4().hex[:3]}"
    r = await client.post('/api/v1/tax-codes/', json={"code": tcode, "description": "VAT 15%", "rate": "15.00", "tax_type": "VAT"})
    assert r.status_code == 200
    tax_id = r.json()["id"]
    # List tax codes
    r = await client.get('/api/v1/tax-codes/')
    assert r.status_code == 200
    assert any(t["id"] == tax_id for t in r.json())
