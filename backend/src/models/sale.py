from app.db import Base
from sqlalchemy import Column, DateTime, ForeignKey, Integer, Numeric, String


class Sale(Base):
    __tablename__ = "sales"
    id = Column(String, primary_key=True)
    timestamp = Column(DateTime, nullable=False)
    cashier_id = Column(String, ForeignKey("users.id"), nullable=False)
    total = Column(Numeric(12, 2), nullable=False)
    payment_method = Column(String, nullable=True)
    offline_id = Column(String, nullable=True)


class SaleLine(Base):
    __tablename__ = "sale_lines"
    id = Column(String, primary_key=True)
    sale_id = Column(String, ForeignKey("sales.id"), nullable=False)
    item_id = Column(String, ForeignKey("items.id"), nullable=False)
    quantity = Column(Integer, nullable=False)
    applied_unit_price = Column(Numeric(10, 2), nullable=False)
