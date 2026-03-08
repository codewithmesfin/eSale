import pytest
from uuid import uuid4

@pytest.mark.anyio
async def test_api_and_einvoice_credentials_crud(client):
    # Authenticate test client
    email = f"user_{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    r = await client.post('/api/v1/auth/signup', json={"email": email, "password": password})
    assert r.status_code in (200, 201)
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": password})
    assert r.status_code == 200
    token = r.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # API credentials via JSON body
    r = await client.post('/api/v1/api-credentials/', json={"name": "Integration A"}, headers=headers)
    assert r.status_code == 200
    data = r.json()
    assert data["api_key"] and data["secret"]
    r = await client.get('/api/v1/api-credentials/', headers=headers)
    assert r.status_code == 200
    assert any(c["api_key"] == data["api_key"] for c in r.json())

    # eInvoice credentials via JSON body
    r = await client.post('/api/v1/einvoice-credentials/', json={"client_id": "cid", "client_secret": "secret", "api_key": "k", "tin": "123"}, headers=headers)
    assert r.status_code == 200
    r = await client.get('/api/v1/einvoice-credentials/', headers=headers)
    assert r.status_code == 200
    assert isinstance(r.json(), list)
