from httpx import AsyncClient
import pytest
from app.main import app

@pytest.mark.anyio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        resp = await ac.get('/healthz')
        assert resp.status_code == 200
        assert resp.json()["status"] == "ok"
