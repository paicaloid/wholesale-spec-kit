from datetime import UTC, datetime
from decimal import ROUND_HALF_UP, Decimal
from uuid import uuid4

from app.db import get_db
from fastapi import APIRouter, Depends, HTTPException
from models.item import Item
from models.pricing_rule import PricingRule
from models.sale import Sale, SaleLine
from services.auth_service import verify_pin
from services.inventory_service import append_transaction, current_stock
from services.pricing_service import select_unit_price
from sqlalchemy.orm import Session

router = APIRouter()


@router.post("/checkout", status_code=201)
def checkout(payload: dict, db: Session = Depends(get_db)):
    lines = payload.get("lines")
    if not lines:
        raise HTTPException(status_code=422, detail="lines required")
    cashier_id = payload.get("cashier_id")
    override = bool(payload.get("override_negative_stock"))
    manager_pin = payload.get("manager_pin")

    # Validate override policy
    manager_user = None
    if override:
        manager_user = verify_pin(manager_pin or "")
        if not manager_user or manager_user.get("role") != "manager":
            raise HTTPException(
                status_code=401, detail="manager pin required for override"
            )

    # Calculate totals with pricing rules and enforce stock policy
    sale_id = str(uuid4())
    sale_total = Decimal("0.00")
    now = datetime.now(UTC)

    sale_obj = Sale(
        id=sale_id, timestamp=now, cashier_id=cashier_id or "", total=Decimal("0.00")
    )
    db.add(sale_obj)
    db.flush()

    for line in lines:
        item_id = line.get("item_id")
        quantity = int(line.get("quantity", 0))
        if not item_id or quantity <= 0:
            raise HTTPException(status_code=422, detail="invalid line")

        item = db.get(Item, item_id)
        if not item:
            raise HTTPException(status_code=422, detail="item not found")

        # Stock check
        stock = current_stock(db, item_id)
        if stock - quantity < 0 and not override:
            raise HTTPException(
                status_code=409, detail="insufficient stock; override required"
            )

        # Pricing
        rules = db.query(PricingRule).filter(PricingRule.item_id == item_id).all()
        rule_dicts = [
            {
                "min_quantity": r.min_quantity,
                "unit_price": float(r.unit_price),
                "start_date": r.start_date,
                "end_date": r.end_date,
                "priority": r.priority,
            }
            for r in rules
        ]
        unit_price = Decimal(
            str(select_unit_price(float(item.base_price), rule_dicts, quantity))
        )
        line_total = unit_price * Decimal(quantity)
        sale_total += line_total

        line_obj = SaleLine(
            id=str(uuid4()),
            sale_id=sale_id,
            item_id=item_id,
            quantity=quantity,
            applied_unit_price=unit_price,
        )
        db.add(line_obj)

        # Append inventory transaction (negative for sale)
        append_transaction(
            db,
            item_id=item_id,
            quantity=-quantity,
            type="sale",
            actor_id=cashier_id or "",
            reference_id=sale_id,
            note=None,
            override_approved_by=(manager_user["id"] if manager_user else None),
        )

    # Receipt-level rounding
    sale_total = sale_total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    sale_obj.total = sale_total
    db.commit()

    return {
        "id": sale_id,
        "timestamp": now.isoformat(),
        "cashier_id": cashier_id,
        "total": float(sale_total),
    }
