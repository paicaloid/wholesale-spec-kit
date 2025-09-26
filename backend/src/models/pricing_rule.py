from app.db import Base
from sqlalchemy import Column, ForeignKey, Integer, Numeric, String


class PricingRule(Base):
    __tablename__ = "pricing_rules"
    id = Column(String, primary_key=True)
    item_id = Column(String, ForeignKey("items.id"), nullable=False)
    min_quantity = Column(Integer, nullable=False)
    unit_price = Column(Numeric(10, 2), nullable=False)
    start_date = Column(String, nullable=True)
    end_date = Column(String, nullable=True)
    priority = Column(Integer, default=0)
