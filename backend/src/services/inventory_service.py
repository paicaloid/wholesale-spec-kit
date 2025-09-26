from datetime import UTC, datetime
from uuid import uuid4

from models.inventory_transaction import InventoryTransaction
from sqlalchemy import func, select
from sqlalchemy.orm import Session


def current_stock(db: Session, item_id: str) -> int:
    q = select(func.coalesce(func.sum(InventoryTransaction.quantity), 0)).where(
        InventoryTransaction.item_id == item_id
    )
    return int(db.execute(q).scalar_one())


def append_transaction(
    db: Session,
    *,
    item_id: str,
    quantity: int,
    type: str,
    actor_id: str,
    reference_id: str | None = None,
    note: str | None = None,
    override_approved_by: str | None = None,
):
    tx = InventoryTransaction(
        id=str(uuid4()),
        item_id=item_id,
        quantity=quantity,
        type=type,
        timestamp=datetime.now(UTC),
        actor_id=actor_id,
        reference_id=reference_id,
        note=note,
        override_approved_by=override_approved_by,
    )
    db.add(tx)
    db.commit()
    return tx
