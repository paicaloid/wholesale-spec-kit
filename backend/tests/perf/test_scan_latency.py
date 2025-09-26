import time

from app.main import app
from fastapi.testclient import TestClient


def test_scan_latency_smoke():
    client = TestClient(app)
    t0 = time.time()
    resp = client.get("/api/items", params={"q": ""})
    dt = (time.time() - t0) * 1000
    assert resp.status_code == 200
    assert dt < 5000  # loose smoke target, optimize later
