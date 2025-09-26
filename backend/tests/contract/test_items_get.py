from fastapi.testclient import TestClient


def test_items_search_contract(client: TestClient):
    resp = client.get("/api/items", params={"q": "milk"})
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
