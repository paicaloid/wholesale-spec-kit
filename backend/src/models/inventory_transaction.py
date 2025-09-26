from app.db import Base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, String


class InventoryTransaction(Base):
    __tablename__ = "inventory_transactions"
    id = Column(String, primary_key=True)
    item_id = Column(String, ForeignKey("items.id"), nullable=False)
    type = Column(String, nullable=False)  # sale, receipt, adjust
    quantity = Column(Integer, nullable=False)
    timestamp = Column(DateTime, nullable=False)
    reference_id = Column(String, nullable=True)
    actor_id = Column(String, ForeignKey("users.id"), nullable=False)
    note = Column(String, nullable=True)
    override_approved_by = Column(String, ForeignKey("users.id"), nullable=True)
