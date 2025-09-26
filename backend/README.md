# Wholesale POS Backend

## Quick Start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Tests

```bash
/Users/pai/ws/wholesale-pos/.venv/bin/python -m pytest -q
```

## Seed Sample Data

```bash
/Users/pai/ws/wholesale-pos/.venv/bin/python -m app.seed
```

Sample PINs: cashier `1234`, manager `9999`

## Minimal Frontend

Open `frontend/index.html` with a static server (e.g., VS Code Live Server or Python):

```bash
cd ..
python3 -m http.server 5500
# then open http://localhost:5500/frontend/index.html
```
