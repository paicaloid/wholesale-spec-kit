<!--
Sync Impact Report
- Version change: 0.0.0 → 1.0.0 (initial adoption)
- Modified principles: N/A (all new)
- Added sections: Core Principles; Additional Constraints & Standards; Development Workflow & Quality Gates; Governance
- Removed sections: None
- Templates requiring updates:
	✅ .specify/templates/plan-template.md (version reference synced)
	✅ .specify/templates/spec-template.md (no changes needed)
	✅ .specify/templates/tasks-template.md (no changes needed)
	⚠️ .specify/templates/commands/* (N/A in repo)
	⚠️ README.md, docs/quickstart.md (not present)
- Follow-up TODOs: None
-->

# Wholesale POS Constitution

## Core Principles

### I. Test-First, Contract-Driven Development (NON-NEGOTIABLE)
The project MUST follow TDD: write failing tests and contracts before
implementation; only implement to make tests pass; then refactor. Public APIs
and critical workflows (checkout, stock updates, reports) MUST have contract
tests derived from OpenAPI/GraphQL or explicit interface specs. Builds MUST
fail when contracts or tests are broken.

### II. Web Server Architecture with Barcode Input Support
The system MUST run as a web server with a browser-based POS UI. The UI MUST
accept barcode scanner input via keyboard-wedge devices and paste events, with
focus management to ensure scan-to-cart works without mouse interaction. The
system MUST support common barcode formats (e.g., EAN-13, UPC-A, Code 128) at a
minimum via decoding on the client or server. Aural/visual feedback on successful
scan MUST be provided.

### III. Stock Integrity and Transactional Consistency (NON-NEGOTIABLE)
All inventory changes MUST be represented as append-only transactions (sale,
return, adjustment, receipt). Current stock is the sum of transactions. The
system MUST prevent negative stock unless explicitly allowed by policy and
logged. Every sale MUST atomically decrement stock; refunds MUST reverse stock.
An immutable audit log with timestamp, actor, and rationale MUST be retained.

### IV. Observability and Error Handling
The system MUST emit structured logs with correlation/trace IDs for each request
and user action. Metrics MUST capture checkout latency, scan-to-cart latency,
stock update time, and error rates. PII in logs MUST be minimized or redacted.
User-facing errors MUST be actionable and not leak stack traces.

### V. Simplicity, Security, and Versioning Discipline
Prefer the simplest design that meets requirements. Role-based access MUST be
enforced at minimum for cashier vs manager functions. Secrets MUST NOT be stored
in source control. Backward-incompatible API/UI changes MUST follow semantic
versioning with migration notes.

## Additional Constraints & Standards

- Performance: Median scan-to-cart latency MUST be ≤200ms on a typical POS
	workstation and browser; p95 checkout completion time SHOULD be ≤3s under
	normal load.
- Browser Support: Latest stable Chrome and Safari on macOS are required; other
	modern browsers SHOULD function.
- Data Model: Items MUST have SKU, barcode(s), name, price, tax category, and
	stock unit. Barcodes MUST map uniquely to an item/variant.
- Internationalization: Prices and dates MUST render using locale-aware formats
	where configured.
- Backup/Recovery: Database backups MUST be automated daily at minimum.
- Offline Tolerance: If internet connectivity is intermittent, the system MUST
	queue sales locally and sync when online, or the deployment MUST document
	constraints when offline mode is not provided.

## Development Workflow & Quality Gates

- Tests: Unit, integration, and contract tests MUST exist for checkout and
	stock transitions before implementation. CI MUST run tests on every change.
- Code Review: All changes MUST be reviewed; changes violating principles MUST
	be rejected.
- Lint/Format/SCA: Linting, formatting, and dependency vulnerability checks MUST
	run in CI and pass before merge.
- Releases: Each release MUST include a changelog and, when applicable,
	migration steps for data/schema and operational notes.

## Governance

- Authority: This constitution supersedes other practices. Conflicts MUST be
	resolved by amending the conflicting artifacts to comply with this document.
- Amendment Procedure: Propose changes via PR including a migration/impact
	analysis. Approval by project owner is REQUIRED. Upon merge, update version
	and set Last Amended date.
- Versioning Policy: Semantic versioning is used for this constitution.
	MAJOR = backward-incompatible governance/principle change; MINOR = new
	principle/section or materially expanded guidance; PATCH = clarifications.
- Compliance Reviews: PR reviewers MUST verify adherence to Core Principles and
	Quality Gates. Non-compliant changes MUST NOT be merged.

**Version**: 1.0.0 | **Ratified**: 2025-09-23 | **Last Amended**: 2025-09-23