from app.db import Base
from sqlalchemy import Boolean, Column, Integer, Numeric, String
from sqlalchemy.dialects.sqlite import JSON


class Item(Base):
    __tablename__ = "items"
    id = Column(String, primary_key=True)
    sku = Column(String, unique=True, nullable=False)
    name = Column(String, nullable=False)
    barcodes = Column(JSON, default=list)
    base_price = Column(Numeric(10, 2), nullable=False)
    tax_category = Column(String, nullable=True)
    reorder_point = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
