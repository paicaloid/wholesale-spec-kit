from fastapi.testclient import TestClient


def test_low_stock_report_contract(client: TestClient):
    resp = client.get("/api/reports/low-stock")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
