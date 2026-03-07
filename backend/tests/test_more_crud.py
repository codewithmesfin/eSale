import pytest
from uuid import uuid4

@pytest.mark.anyio
async def test_more_crud_endpoints(client, db_session):
    # Authenticate test client
    email = f"user_{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    r = await client.post('/api/v1/auth/signup', json={"email": email, "password": password})
    assert r.status_code in (200, 201)
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": password})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Party via JSON
    r = await client.post('/api/v1/parties/', json={"legal_name": "Cust A", "type": "customer"}, headers=headers)
    assert r.status_code == 200
    party = r.json()

    # Payment method via JSON
    r = await client.post('/api/v1/payment-methods/', json={"name": "Cash", "type": "cash"}, headers=headers)
    assert r.status_code == 200

    # Sales receipt + SRI (SRI remains param until endpoint is converted)
    r = await client.post('/api/v1/receipts/', json={"receipt_number": f"R-{uuid4().hex[:6]}", "collected_amount": "10.00"}, headers=headers)
    assert r.status_code == 200
    receipt_id = r.json()["id"]
    r = await client.post('/api/v1/sales-receipt-invoices/', params={"receipt_id": receipt_id, "invoice_irn": "IRN-XYZ", "invoice_paid_amount": 10.0}, headers=headers)
    assert r.status_code == 200

    # Withholding (remains param until endpoint is converted)
    r = await client.post('/api/v1/withholdings/', params={"receipt_number": f"W-{uuid4().hex[:6]}", "amount": 5.0}, headers=headers)
    assert r.status_code == 200

    # List endpoints with auth
    r = await client.get('/api/v1/credit-notes/', headers=headers)
    assert r.status_code == 200
    r = await client.get('/api/v1/debit-notes/', headers=headers)
    assert r.status_code == 200
    r = await client.get('/api/v1/returns/', headers=headers)
    assert r.status_code == 200

    # Role-permissions and tenant-users minimal list
    r = await client.get('/api/v1/role-permissions/', headers=headers)
    assert r.status_code == 200
    r = await client.get('/api/v1/tenant-users/', headers=headers)
    assert r.status_code == 200
