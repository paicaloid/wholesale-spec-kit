# Tasks: Wholesale POS Core (001-build-an-pos)

**Input**: Design documents from `/specs/001-build-an-pos/`
**Prerequisites**: `plan.md` (required), `research.md`, `data-model.md`, `contracts/`, `quickstart.md`

## Execution Flow (main)
```
1. Load plan.md and confirm project structure (web app: backend + frontend)
2. Extract entities from data-model.md → model tasks
3. Extract endpoints from contracts/openapi.yaml → contract tests + implementation
4. Extract scenarios from quickstart.md → integration tests
5. Order tasks: Setup → Tests → Models → Services → Endpoints → Integration → Polish
6. Mark [P] for tasks in different files with no dependencies
```

## Format: `[ID] [P?] Description`
- [P]: Can run in parallel (different files, no dependencies)
- Include exact file paths in descriptions

## Phase 3.1: Setup
- [x] T001 Create backend project structure per plan in `backend/` with `src/app`, `src/models`, `src/services`, `src/api`, and test dirs `backend/tests/{contract,integration,unit}`
- [x] T002 Initialize Python project with dependencies and config: create `backend/pyproject.toml` (or `requirements.txt`), `backend/pytest.ini`, and `.gitignore`
- [x] T003 [P] Scaffold minimal FastAPI app in `backend/src/app/main.py` exposing health route `/healthz`
- [x] T004 [P] Add test scaffolding: `backend/tests/conftest.py` with `TestClient` fixture, and `backend/tests/__init__.py`

## Phase 3.2: Tests First (TDD) — MUST FAIL BEFORE 3.3
- [x] T005 [P] Contract test POST `/api/auth/login-pin` in `backend/tests/contract/test_auth_login_pin.py`
- [x] T006 [P] Contract test GET `/api/items` in `backend/tests/contract/test_items_get.py`
- [x] T007 [P] Contract test POST `/api/checkout` in `backend/tests/contract/test_checkout_post.py`
- [x] T008 [P] Contract test GET `/api/reports/low-stock` in `backend/tests/contract/test_reports_low_stock_get.py`
- [x] T009 Integration test: scan-to-cart bulk pricing scenario in `backend/tests/integration/test_bulk_pricing.py`
- [x] T010 Integration test: stock decrement and ledger recording in `backend/tests/integration/test_stock_ledger.py`
- [x] T011 Integration test: negative stock requires manager override in `backend/tests/integration/test_negative_stock_override.py`

## Phase 3.3: Core Models & Services (ONLY after tests are failing)
- [x] T012 [P] Model `Item` in `backend/src/models/item.py` (sku, name, barcodes, base_price, tax_category, reorder_point, is_active)
- [x] T013 [P] Model `PricingRule` in `backend/src/models/pricing_rule.py`
- [x] T014 [P] Model `User` in `backend/src/models/user.py` (role, name, pin_hash)
- [x] T015 [P] Model `Sale` and `SaleLine` in `backend/src/models/sale.py`
- [x] T016 [P] Model `InventoryTransaction` in `backend/src/models/inventory_transaction.py`
- [x] T017 Pricing service for rule selection and effective unit price in `backend/src/services/pricing_service.py`
- [x] T018 Inventory service for append-only ledger and stock checks in `backend/src/services/inventory_service.py`

## Phase 3.4: API Endpoints (make contract tests pass)
- [x] T019 Implement POST `/api/auth/login-pin` in `backend/src/api/auth.py`
- [x] T020 Implement GET `/api/items` (search by `q` or `barcode`) in `backend/src/api/items.py`
- [x] T021 Implement POST `/api/checkout` with override logic in `backend/src/api/checkout.py`
- [x] T022 Implement GET `/api/reports/low-stock` in `backend/src/api/reports.py`
- [x] T023 Wire routers in `backend/src/app/main.py` and mount under `/api`

## Phase 3.5: Integration & Infrastructure
- [x] T024 Database setup using SQLite with SQLAlchemy in `backend/src/app/db.py` and Alembic-free simple metadata creation
- [x] T025 Auth/session helpers for PIN verification and simple bearer token in `backend/src/services/auth_service.py`
- [x] T026 Request/response logging and request IDs in `backend/src/app/middleware.py`
- [x] T027 Error handling with safe messages in `backend/src/app/errors.py`

## Phase 3.6: Polish & Validation
- [ ] T028 [P] Unit tests for pricing service edge cases in `backend/tests/unit/test_pricing_service.py`
- [ ] T029 [P] Unit tests for inventory service negative stock and overrides in `backend/tests/unit/test_inventory_service.py`
- [ ] T030 Performance test harness for scan-to-cart timing in `backend/tests/perf/test_scan_latency.py`
- [ ] T031 [P] Update feature docs: add `backend/README.md` with run instructions and link to `specs/001-build-an-pos/quickstart.md`
- [ ] T032 Validate quickstart scenarios manually and record outcomes in `specs/001-build-an-pos/quickstart.md` (checkboxes)

## Dependencies
- Tests (T005–T011) must be written and failing before implementation (T012+)
- Models (T012–T016) unblock services (T017–T018); services unblock endpoints (T019–T022)
- DB setup (T024) required before endpoints that hit persistence
- Middleware/errors (T026–T027) can be added after basic endpoints work

## Parallel Execution Examples
```
# Example 1: Write contract tests in parallel
T005, T006, T007, T008  # different test files

# Example 2: Model files in parallel
T012, T013, T014, T015, T016  # independent files
```

## Validation Checklist
- [ ] All contracts have contract tests (T005–T008)
- [ ] All entities have models (T012–T016)
- [ ] Tests precede implementation
- [ ] [P] tasks do not touch the same file
- [ ] Endpoints implemented match OpenAPI 3.1.0
