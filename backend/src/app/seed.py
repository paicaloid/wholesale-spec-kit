from decimal import Decimal
from uuid import uuid4

from models.item import Item
from models.pricing_rule import PricingRule
from models.user import User
from services.inventory_service import append_transaction
from sqlalchemy.orm import Session

from app.db import SessionLocal, init_db


def seed():
    init_db()
    db: Session = SessionLocal()
    try:
        # Users
        if not db.get(User, "00000000-0000-0000-0000-000000000123"):
            db.add(
                User(
                    id="00000000-0000-0000-0000-000000000123",
                    role="cashier",
                    name="Cashier",
                    pin_hash="1234",
                )
            )
        if not db.get(User, "00000000-0000-0000-0000-000000000999"):
            db.add(
                User(
                    id="00000000-0000-0000-0000-000000000999",
                    role="manager",
                    name="Manager",
                    pin_hash="9999",
                )
            )

        # Items
        milk_id = "11111111-1111-1111-1111-111111111111"
        if not db.get(Item, milk_id):
            db.add(
                Item(
                    id=milk_id,
                    sku="MILK-1L",
                    name="Milk 1L",
                    barcodes=["8850000000011"],
                    base_price=Decimal("10.00"),
                    tax_category="standard",
                    reorder_point=5,
                    is_active=True,
                )
            )
        rice_id = "22222222-2222-2222-2222-222222222222"
        if not db.get(Item, rice_id):
            db.add(
                Item(
                    id=rice_id,
                    sku="RICE-5KG",
                    name="Rice 5kg",
                    barcodes=["8850000000028"],
                    base_price=Decimal("120.00"),
                    tax_category="standard",
                    reorder_point=3,
                    is_active=True,
                )
            )

        db.flush()

        # Pricing rules
        pr_id = str(uuid4())
        if (
            not db.query(PricingRule)
            .filter(PricingRule.item_id == milk_id, PricingRule.min_quantity == 12)
            .first()
        ):
            db.add(
                PricingRule(
                    id=pr_id,
                    item_id=milk_id,
                    min_quantity=12,
                    unit_price=Decimal("9.00"),
                    start_date=None,
                    end_date=None,
                    priority=0,
                )
            )

        db.commit()

        # Seed initial stock via inventory transactions
        append_transaction(
            db, item_id=milk_id, quantity=50, type="receipt", actor_id="system"
        )
        append_transaction(
            db, item_id=rice_id, quantity=10, type="receipt", actor_id="system"
        )
        print("Seed completed.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
