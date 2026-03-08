from httpx import AsyncClient
import pytest
from app.main import app

@pytest.mark.anyio
async def test_create_and_list_tenant():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post('/api/v1/tenants/', json={"name": "Acme Inc."})
        assert r.status_code == 200
        data = r.json()
        assert data["name"] == "Acme Inc."
        r2 = await ac.get('/api/v1/tenants/')
        assert r2.status_code == 200
        assert isinstance(r2.json(), list)
