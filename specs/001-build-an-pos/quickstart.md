# Quickstart: Wholesale POS Core (Phase 1)

## Prerequisites
- Python 3.11
- pip

## Steps
1. Create and activate a virtual environment
2. Install dependencies
3. Run the API server
4. Execute quick tests (manual) covering scenarios

## Commands
```bash
python -m venv .venv
source .venv/bin/activate
pip install fastapi uvicorn[standard] httpx pytest pydantic
uvicorn app.main:app --reload
```

## Scenarios
- [ ] Scan item under threshold → unit price = base price.
- [ ] Scan until quantity >= 12 → unit price = bulk price.
- [ ] Finalize sale → stock decrements, sale recorded.
- [ ] Low-stock report lists items below reorder_point.
- [ ] Offline: simulate by stopping server; queue a sale; restart; verify sync.
- [ ] Negative stock attempt → requires manager PIN.
- [ ] No returns available.
