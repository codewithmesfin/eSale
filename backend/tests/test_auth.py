import pytest
from uuid import uuid4

@pytest.mark.anyio
async def test_signup_login_me_password_reset_and_refresh(client):
    email = f"user_{uuid4().hex[:8]}@example.com"
    password = "Passw0rd!123"
    # Signup
    r = await client.post('/api/v1/auth/signup', json={"email": email, "password": password})
    assert r.status_code == 201
    # Login
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": password})
    assert r.status_code == 200
    data = r.json()
    access_token = data["access_token"]
    refresh_token = data["refresh_token"]
    assert access_token and refresh_token
    # Me
    r = await client.get('/api/v1/auth/me', headers={"Authorization": f"Bearer {access_token}"})
    assert r.status_code == 200
    assert r.json()["email"] == email
    # Refresh
    r = await client.post('/api/v1/auth/refresh', json={"refresh_token": refresh_token})
    assert r.status_code == 200
    data2 = r.json()
    assert data2["access_token"] and data2["refresh_token"]
    # Password reset request
    r = await client.post('/api/v1/auth/request-password-reset', json={"email": email})
    assert r.status_code == 200
    reset_token = r.json().get("token")
    assert reset_token
    # Reset password
    new_password = "N3wP@ssw0rd!"
    r = await client.post('/api/v1/auth/reset-password', json={"token": reset_token, "new_password": new_password})
    assert r.status_code == 200
    # Login with new password
    r = await client.post('/api/v1/auth/login', data={"username": email, "password": new_password})
    assert r.status_code == 200
