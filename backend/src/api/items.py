from app.db import get_db
from fastapi import APIRouter, Depends
from models.item import Item
from sqlalchemy import func, select
from sqlalchemy.orm import Session

router = APIRouter()


@router.get("/items")
def search_items(
    q: str | None = None, barcode: str | None = None, db: Session = Depends(get_db)
):
    stmt = select(Item)
    if q:
        q_like = f"%{q.lower()}%"
        stmt = stmt.where(func.lower(Item.name).like(q_like))
    items = db.execute(stmt).scalars().all()
    if barcode:
        items = [i for i in items if barcode in (i.barcodes or [])]
    return [
        {
            "id": i.id,
            "sku": i.sku,
            "name": i.name,
            "barcodes": i.barcodes or [],
            "base_price": float(i.base_price),
            "tax_category": i.tax_category,
            "reorder_point": i.reorder_point,
        }
        for i in items
    ]
