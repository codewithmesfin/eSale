import pytest
from uuid import uuid4


@pytest.mark.anyio
async def test_pos_terminals_crud(client, db_session):
    """Test POS Terminal CRUD operations"""
    # Create user and authenticate
    email = f"user_{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    r = await client.post('/api/v1/auth/signup', json={"email": email, "password": password})
    assert r.status_code in (200, 201)
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": password})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create POS Terminal
    r = await client.post('/api/v1/pos-terminals/', json={
        "name": "Main POS",
        "terminal_code": "POS-001",
        "location": "Store Front"
    }, headers=headers)
    assert r.status_code == 200
    terminal = r.json()
    terminal_id = terminal["id"]

    # Get terminal
    r = await client.get(f'/api/v1/pos-terminals/{terminal_id}', headers=headers)
    assert r.status_code == 200
    assert r.json()["name"] == "Main POS"

    # Update terminal
    r = await client.put(f'/api/v1/pos-terminals/{terminal_id}', json={
        "location": "Store Back"
    }, headers=headers)
    assert r.status_code == 200

    # List terminals
    r = await client.get('/api/v1/pos-terminals/', headers=headers)
    assert r.status_code == 200
    assert len(r.json()) >= 1


@pytest.mark.anyio
async def test_orders_crud(client, db_session):
    """Test Order CRUD operations"""
    # Create user and authenticate
    email = f"user_{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    r = await client.post('/api/v1/auth/signup', json={"email": email, "password": password})
    assert r.status_code in (200, 201)
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": password})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create Order
    r = await client.post('/api/v1/orders/', json={
        "order_number": "ORD-2024-001",
        "status": "pending",
        "subtotal": 100.00,
        "grand_total": 115.00,
        "tax_total": 15.00,
        "items": [
            {
                "line_number": 1,
                "quantity": 2,
                "unit_price": 50.00,
                "total_line_amount": 100.00
            }
        ]
    }, headers=headers)
    assert r.status_code == 200
    order = r.json()
    order_id = order["id"]

    # Get order
    r = await client.get(f'/api/v1/orders/{order_id}', headers=headers)
    assert r.status_code == 200
    assert r.json()["order_number"] == "ORD-2024-001"

    # Update order
    r = await client.put(f'/api/v1/orders/{order_id}', json={
        "status": "confirmed"
    }, headers=headers)
    assert r.status_code == 200

    # List orders
    r = await client.get('/api/v1/orders/', headers=headers)
    assert r.status_code == 200


@pytest.mark.anyio
async def test_pos_shifts_crud(client, db_session):
    """Test POS Shift operations"""
    # Create user and authenticate
    email = f"user_{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    r = await client.post('/api/v1/auth/signup', json={"email": email, "password": password})
    assert r.status_code in (200, 201)
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": password})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Create POS Terminal first
    r = await client.post('/api/v1/pos-terminals/', json={
        "name": "Test POS",
        "terminal_code": "POS-TEST"
    }, headers=headers)
    assert r.status_code == 200
    terminal_id = r.json()["id"]

    # Open Shift
    r = await client.post('/api/v1/pos-shifts/open', json={
        "pos_terminal_id": terminal_id,
        "opening_cash": 500.00
    }, headers=headers)
    assert r.status_code == 200
    shift = r.json()
    shift_id = shift["id"]

    # Get shift
    r = await client.get(f'/api/v1/pos-shifts/{shift_id}', headers=headers)
    assert r.status_code == 200

    # Close shift
    r = await client.post(f'/api/v1/pos-shifts/{shift_id}/close', json={
        "actual_cash": 750.00,
        "notes": "Day ended"
    }, headers=headers)
    assert r.status_code == 200
    assert r.json()["status"] == "closed"


@pytest.mark.anyio
async def test_reports_endpoints(client, db_session):
    """Test Reports endpoints"""
    # Create user and authenticate
    email = f"user_{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    r = await client.post('/api/v1/auth/signup', json={"email": email, "password": password})
    assert r.status_code in (200, 201)
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": password})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # Test daily sales endpoint
    r = await client.get('/api/v1/reports/daily-sales', headers=headers)
    assert r.status_code == 200

    # Test inventory balance endpoint
    r = await client.get('/api/v1/reports/inventory-balance', headers=headers)
    assert r.status_code == 200
