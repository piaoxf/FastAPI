import uuid


async def test_register_and_login(client):
    suffix = uuid.uuid4().hex[:8]
    payload = {
        "email": f"user_{suffix}@example.com",
        "username": f"user_{suffix}",
        "password": "secret123",
        "full_name": "Test",
    }
    r = await client.post("/api/v1/auth/register", json=payload)
    assert r.status_code == 200, r.text
    assert r.json()["data"]["username"] == payload["username"]

    r = await client.post(
        "/api/v1/auth/login",
        data={"username": payload["username"], "password": payload["password"]},
    )
    assert r.status_code == 200, r.text
    token = r.json()["access_token"]

    r = await client.get("/api/v1/users/me", headers={"Authorization": f"Bearer {token}"})
    assert r.status_code == 200
    assert r.json()["data"]["username"] == payload["username"]
