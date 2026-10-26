from sqlalchemy.orm import Session
from repository.schema.schema import Menu, Orders, OrderItems
from datetime import datetime
from utils.custom_exception import DatabaseException,OrderCreationException
from utils.error_logger import log_error


def get_menu_items(db: Session):
    try:
        menu_items = db.query(Menu).filter(Menu.is_active == True).all()
        return menu_items
    
    except Exception as e:
        log_error(e)
        raise DatabaseException("Failed to fetch menu items")


def get_menu_item_by_name(db: Session, item_name: str):
    try:
        normalized_name = (item_name or "").strip()
        if not normalized_name:
            return None
        item = (
            db.query(Menu)
            .filter(Menu.item.ilike(normalized_name), Menu.is_active.is_(True))
            .first()
        )
        return item
    except Exception as e:
        log_error(e)
        raise DatabaseException("Failed to fetch the specific menu items")

def create_order(db: Session, total_amount: float):
    try:
        new_order = Orders(
            total_amount=total_amount,
            order_status="confirmed",
            created_at=datetime.utcnow(),
            created_by="chatbot",
        )
        db.add(new_order)
        db.flush()
        return new_order
    except Exception as e:
        log_error(e)
        raise OrderCreationException()


def create_order_item(db: Session, order_id: str, menu_id: str, quantity: int, sub_total: float):
    try:
        order_item = OrderItems(
            order_id=order_id,
            menu_id=menu_id,
            quantity=quantity,
            sub_total=sub_total,
        )
        db.add(order_item)
        db.flush()
        return order_item
    except Exception as e:
        log_error(e)
        raise OrderCreationException()


def get_order_status(db: Session, order_id: str):
    try:
        order = db.query(Orders).filter(Orders.order_id == order_id).first()
        return order
    except Exception as e:
        log_error(e)
        raise DatabaseException("Failed to fetch order status")
