from app.db import get_db
from fastapi import APIRouter, Depends
from models.item import Item
from services.inventory_service import current_stock
from sqlalchemy import select
from sqlalchemy.orm import Session

router = APIRouter()


@router.get("/reports/low-stock")
def low_stock(db: Session = Depends(get_db)):
    items = db.execute(select(Item)).scalars().all()
    result = []
    for i in items:
        stock = current_stock(db, i.id)
        if stock <= (i.reorder_point or 0):
            result.append(
                {
                    "item_id": i.id,
                    "sku": i.sku,
                    "name": i.name,
                    "current_stock": stock,
                    "reorder_point": i.reorder_point,
                }
            )
    return result
