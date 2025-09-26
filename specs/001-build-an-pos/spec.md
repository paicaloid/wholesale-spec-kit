# Feature Specification: Wholesale POS Core

**Feature Branch**: `001-build-an-pos`  
**Created**: 2025-09-23  
**Status**: Draft  
**Input**: User description: "Build an POS web application to help me run my wholesale store smoothly. The current problem is\n1. Only few people know all the price of the item, so when i can't go to the store, i have to answer the message when someone that operate the store doesn't know the price\n2. I want a adjust price like promotion when customer buy as bulk. example 1 item is 10 bath but if they buy 12, price is reduce to 9 per item\n3. want to track the stock so i can see which item i need to order to my inventory"

## Execution Flow (main)
```
1. Parse user description from Input
   → If empty: ERROR "No feature description provided"
2. Extract key concepts from description
   → Identify: actors, actions, data, constraints
3. For each unclear aspect:
   → Mark with [NEEDS CLARIFICATION: specific question]
4. Fill User Scenarios & Testing section
   → If no clear user flow: ERROR "Cannot determine user scenarios"
5. Generate Functional Requirements
   → Each requirement must be testable
   → Mark ambiguous requirements
6. Identify Key Entities (if data involved)
7. Run Review Checklist
   → If any [NEEDS CLARIFICATION]: WARN "Spec has uncertainties"
   → If implementation details found: ERROR "Remove tech details"
8. Return: SUCCESS (spec ready for planning)
```

---

## ⚡ Quick Guidelines
- ✅ Focus on WHAT users need and WHY
- ❌ Avoid HOW to implement (no tech stack, APIs, code structure)
- 👥 Written for business stakeholders, not developers

### Section Requirements
- **Mandatory sections**: Must be completed for every feature
- **Optional sections**: Include only when relevant to the feature
- When a section doesn't apply, remove it entirely (don't leave as "N/A")

### For AI Generation
When creating this spec from a user prompt:
1. **Mark all ambiguities**: Use [NEEDS CLARIFICATION: specific question] for any assumption you'd need to make
2. **Don't guess**: If the prompt doesn't specify something (e.g., "login system" without auth method), mark it
3. **Think like a tester**: Every vague requirement should fail the "testable and unambiguous" checklist item
4. **Common underspecified areas**:
   - User types and permissions
   - Data retention/deletion policies  
   - Performance targets and scale
   - Error handling behaviors
   - Integration requirements
   - Security/compliance needs

---

## Clarifications

### Session 2025-09-23
- Q: Negative stock policy during checkout — what’s allowed? → A: Allow with manager override (approval required)
- Q: Tax handling and rounding — how should totals be calculated? → A: Prices tax-inclusive; round at receipt total
- Q: Offline behavior — allow checkout when offline? → A: Offline checkout allowed; queue and sync later
- Q: POS authentication and session control? → A: Cashier PIN code (4–6 digits); quick user switch
- Q: Returns policy — who can authorize and under what constraints? → A: No return policy

## User Scenarios & Testing *(mandatory)*

### Primary User Story
As a store operator (cashier), I want a POS that shows accurate item prices automatically and applies bulk pricing so I can serve customers without asking for price confirmation, and updates stock in real time so we always know what to reorder.

### Acceptance Scenarios
1. **Given** the cashier scans a barcode for an item priced at 10 THB, **When** the quantity in the cart is less than the bulk threshold, **Then** the unit price remains 10 THB and the line total equals quantity × 10.
2. **Given** an item has a bulk rule "12+ units → 9 THB each", **When** the cashier scans the item until quantity reaches 12, **Then** the unit price updates to 9 THB and the line total equals quantity × 9.
3. **Given** a completed sale with 5 units of item A, **When** the sale is finalized, **Then** the stock on hand for item A decreases by 5 and the transaction is recorded in the inventory ledger.
4. **Given** the manager views low-stock report, **When** stock for any item falls below its reorder point, **Then** that item appears in the reorder list with current quantity and suggested order amount.

### Edge Cases
- Barcode not found: Cashier sees a clear message and can search by name.
- Mixed pricing: If multiple bulk rules exist, the best eligible price is applied deterministically.
- No returns: Sales are final; corrections require manager-approved adjustment transactions (not customer returns).
- Negative stock: Block by default; allow only with manager override. Approval MUST be captured with approver identity and timestamp.
- Taxes/rounding: Prices are tax-inclusive; totals rounded once at receipt level per configured currency rules.
- Offline mode: If the server is unreachable, the POS allows checkout; sales are queued locally and synced to the server when connectivity returns.

## Requirements *(mandatory)*

### Functional Requirements
- **FR-001**: System MUST maintain a searchable product catalog with name, SKU, barcode(s), base price, and active pricing rules.
- **FR-002**: System MUST support barcode scan to add items to cart and increment quantities without mouse interaction.
- **FR-003**: System MUST apply bulk pricing based on quantity thresholds (e.g., 12+ → 9 THB per unit) and update totals instantly.
- **FR-004**: System MUST allow managers to configure pricing rules including thresholds, discounted unit price, and validity period.
- **FR-005**: System MUST finalize a sale and create an immutable inventory transaction that decrements stock per line item.
- **FR-006**: System MUST NOT support customer returns; instead, managers MAY perform stock adjustments with audit trail when necessary.
- **FR-007**: System MUST maintain current stock by summing inventory transactions and prevent negative stock unless explicitly allowed by policy.
- **FR-008**: System MUST provide a low-stock report based on per-item reorder points.
- **FR-009**: System MUST provide user roles (cashier, manager) with permission-controlled access to pricing and reporting.
- **FR-010**: System MUST provide visual/aural feedback on successful scans and pricing changes.
- **FR-011**: System MUST log actions for audit: sale, return, price rule change (who, when, what).
- **FR-012**: System MUST support browser use on latest Chrome/Safari on macOS.
- **FR-013**: System MUST expose acceptance tests for checkout and stock update flows before implementation (constitution compliance).
- **FR-014**: System MUST persist all data required to reconstruct stock levels and order suggestions.

- **FR-015**: System MUST allow negative stock only with manager override; the override MUST capture approver identity, timestamp, and rationale and be recorded on the transaction.
- **FR-016**: Prices are tax-inclusive; the system MUST round once at the receipt total according to currency rules (e.g., standard THB rounding).
 - **FR-017** (resolved): No customer returns supported; managers MAY execute explicit adjustment transactions with required rationale and audit.
- **FR-018**: System MUST support offline checkout by queuing sales locally when the server is unreachable and ensuring eventual sync without data loss or duplication.
- **FR-019**: System MUST reconcile synced offline sales idempotently; conflicts (e.g., stock crossing thresholds) MUST be resolved consistently and logged.
- **FR-020**: Cashiers MUST authenticate using a 4–6 digit PIN with fast user switching (no full logout required).
- **FR-021**: Restricted actions (e.g., negative stock override, pricing rule changes) MUST require manager PIN entry and be audited.

### Key Entities *(include if feature involves data)*
- **Item**: SKU, name, barcode(s), base_price, tax_category, reorder_point, is_active.
- **PricingRule**: item_id, min_quantity, unit_price, start_date, end_date, priority.
- **Sale**: id, timestamp, cashier_id, total, payment_method.
- **SaleLine**: sale_id, item_id, quantity, applied_unit_price.
- **InventoryTransaction**: id, item_id, type (sale, return, receipt, adjust), quantity (signed), timestamp, reference_id, actor_id, note.
- **User**: id, role (cashier, manager), name.

---

## Review & Acceptance Checklist
*GATE: Automated checks run during main() execution*

### Content Quality
- [x] No implementation details (languages, frameworks, APIs)
- [x] Focused on user value and business needs
- [x] Written for non-technical stakeholders
- [x] All mandatory sections completed

### Requirement Completeness
- [x] No [NEEDS CLARIFICATION] markers remain
- [x] Requirements are testable and unambiguous  
- [x] Success criteria are measurable
- [x] Scope is clearly bounded
- [x] Dependencies and assumptions identified

---

## Execution Status
*Updated by main() during processing*

- [x] User description parsed
- [x] Key concepts extracted
- [x] Ambiguities marked
- [x] User scenarios defined
- [x] Requirements generated
- [x] Entities identified
- [ ] Review checklist passed

---
