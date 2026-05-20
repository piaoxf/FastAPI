async def test_health(client):
    resp = await client.get("/api/v1/health")
    assert resp.status_code == 200
    body = resp.json()
    assert body["code"] == 0
    assert body["data"]["status"] == "ok"


async def test_index_page(client):
    resp = await client.get("/")
    assert resp.status_code == 200
    assert "FastAPI" in resp.text or "<html" in resp.text
