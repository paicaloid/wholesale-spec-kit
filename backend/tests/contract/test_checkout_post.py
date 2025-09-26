from fastapi.testclient import TestClient


def test_checkout_contract(client: TestClient):
    payload = {
        "cashier_id": "00000000-0000-0000-0000-000000000000",
        "lines": [{"item_id": "00000000-0000-0000-0000-000000000001", "quantity": 1}],
        "override_negative_stock": False,
    }
    resp = client.post("/api/checkout", json=payload)
    assert resp.status_code in (201, 409, 422)
