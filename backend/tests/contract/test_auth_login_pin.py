from fastapi.testclient import TestClient


def test_login_pin_contract(client: TestClient):
    resp = client.post("/api/auth/login-pin", json={"pin": "1234"})
    assert resp.status_code in (200, 401)
    if resp.status_code == 200:
        body = resp.json()
        assert "token" in body
        assert "user" in body
        assert set(body["user"].keys()) >= {"id", "role", "name"}
