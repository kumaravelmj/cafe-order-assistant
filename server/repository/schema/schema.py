from sqlalchemy import Column, String, Float, Boolean, DateTime, ForeignKey, Integer,Text
from sqlalchemy.orm import declarative_base, relationship
import uuid
from datetime import datetime

Base = declarative_base()


def generate_uuid():
    return str(uuid.uuid4())


# ---------------------------
# Menu Table
# ---------------------------
class Menu(Base):
    __tablename__ = "menu"

    menu_id = Column(String, primary_key=True, default=generate_uuid)
    item = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    tax_percent = Column(Float, default=5)
    is_available = Column(Boolean, default=True)
    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(String, default="system")
    updated_at = Column(DateTime, nullable=True)
    updated_by = Column(String, nullable=True)

    order_items = relationship("OrderItems", back_populates="menu")


# ---------------------------
# Orders Table
# ---------------------------
class Orders(Base):
    __tablename__ = "orders"

    order_id = Column(String, primary_key=True, default=generate_uuid)

    order_status = Column(
        String,
        default="confirmed"
    )  # confirmed, preparing, ready, cancelled

    total_amount = Column(Float, default=0)
    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)
    created_by = Column(String, default="system")
    updated_at = Column(DateTime, nullable=True)

    order_items = relationship("OrderItems", back_populates="order")


# ---------------------------
# Order Items Table
# ---------------------------
class OrderItems(Base):
    __tablename__ = "order_items"

    order_items_id = Column(String, primary_key=True, default=generate_uuid)

    order_id = Column(String, ForeignKey("orders.order_id"))
    menu_id = Column(String, ForeignKey("menu.menu_id"))

    quantity = Column(Integer, nullable=False)
    sub_total = Column(Float, nullable=False)

    is_active = Column(Boolean, default=True)

    created_at = Column(DateTime, default=datetime.utcnow)

    order = relationship("Orders", back_populates="order_items")
    menu = relationship("Menu", back_populates="order_items")

