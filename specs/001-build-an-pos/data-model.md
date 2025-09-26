# Data Model: Wholesale POS Core (Phase 1)

## Entities

### Item
- id (UUID)
- sku (string, unique)
- name (string)
- barcodes (array<string>)
- base_price (decimal)
- tax_category (string)
- reorder_point (integer)
- is_active (boolean)

### PricingRule
- id (UUID)
- item_id (UUID → Item)
- min_quantity (integer)
- unit_price (decimal)
- start_date (date, optional)
- end_date (date, optional)
- priority (integer, default 0)

### Sale
- id (UUID)
- timestamp (datetime)
- cashier_id (UUID → User)
- total (decimal)
- payment_method (enum: cash, card, other)
- offline_id (string, optional)  # for offline queue reconciliation

### SaleLine
- id (UUID)
- sale_id (UUID → Sale)
- item_id (UUID → Item)
- quantity (integer)
- applied_unit_price (decimal)

### InventoryTransaction
- id (UUID)
- item_id (UUID → Item)
- type (enum: sale, receipt, adjust)
- quantity (integer, signed)
- timestamp (datetime)
- reference_id (UUID, optional)  # e.g., Sale.id for sale
- actor_id (UUID → User)
- note (string)
- override_approved_by (UUID → User, optional)  # for negative stock override

### User
- id (UUID)
- role (enum: cashier, manager)
- name (string)
- pin_hash (string)

## Derived Views
- CurrentStock(item_id) = SUM(InventoryTransaction.quantity)
- LowStock = Items with CurrentStock <= reorder_point

## Constraints
- Prevent negative stock unless override present (manager approval metadata).
- PricingRule selection uses max applicable min_quantity; ties resolved by higher priority then most recent.
- Tax-inclusive totals rounded once at receipt total.
