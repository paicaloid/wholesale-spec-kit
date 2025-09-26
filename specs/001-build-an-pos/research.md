# Research: Wholesale POS Core (Phase 0)

Date: 2025-09-23
Branch: 001-build-an-pos

## Decisions
- Backend: Python 3.11 + FastAPI
  - Rationale: rapid TDD, strong typing via Pydantic, easy SQLite support.
  - Alternatives: Go (Gin/Chi) — deferred for later performance iteration.
- DB: SQLite (file-based)
  - Rationale: simple, zero-ops; suits single-store initial deployment.
  - Alternatives: Postgres/MySQL — not needed for MVP.
- Testing: pytest + HTTPX
  - Rationale: common, fast, easy contract/integration tests.
- Auth: Cashier PIN (4–6 digits), manager PIN for overrides
  - Rationale: fast user switching at counter.
- Pricing: Tax-inclusive; rounding at receipt total
  - Rationale: simplified customer experience.
- Offline: Allow checkout offline; queue and sync later
  - Rationale: supports intermittent connectivity.
- Returns: No returns; adjustments only (manager)
  - Rationale: business policy reduces complexity.

## Unknowns (Resolved via Clarify)
- Negative stock policy → manager override only.

## Alternatives Considered
- Backend with Go for concurrency — postponed due to speed of delivering MVP in Python.
- Browser barcode decoding vs. wedge scanner — rely on keyboard-wedge; optional decoding later.

## Non-Functional Targets
- Scan-to-cart median ≤200ms
- Checkout p95 ≤3s
- Structured logs with request IDs; metrics on scan latency, checkout time, stock update latency.
