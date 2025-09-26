from app.db import SessionLocal, init_db
from services.inventory_service import append_transaction, current_stock
from sqlalchemy.orm import Session


def setup_module():
    init_db()


def test_inventory_append_and_sum():
    db: Session = SessionLocal()
    try:
        before = current_stock(db, "item-1")
        append_transaction(
            db, item_id="item-1", quantity=5, type="receipt", actor_id="u1"
        )
        after = current_stock(db, "item-1")
        assert after == before + 5
    finally:
        db.close()


def test_inventory_override_field():
    db: Session = SessionLocal()
    try:
        before = current_stock(db, "item-2")
        tx = append_transaction(
            db,
            item_id="item-2",
            quantity=-1,
            type="sale",
            actor_id="u1",
            override_approved_by="mgr1",
        )
        after = current_stock(db, "item-2")
        assert after == before - 1
        assert tx.override_approved_by == "mgr1"
    finally:
        db.close()
