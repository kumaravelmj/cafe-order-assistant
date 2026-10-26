from routes.mcp_route import router
from repository.database import SessionLocal
from repository.repository import (
    get_menu_item_by_name,
    create_order,
    create_order_item,
    get_order_status,
)
from utils.error_logger import log_error
from utils.custom_exception import MenuNotFoundException,OrderNotFoundException,OrderCreationException,DatabaseException



@router.tool()
def place_order(items: list) -> str:
    """
    Place a coffee order only after the customer has explicitly confirmed the exact items and quantities.
    Do not use this tool for an unconfirmed order request.

    Args:
        items: List of order items.
        Example:
        [
            {"item": "Cappuccino", "quantity": 2},
            {"item": "Latte", "quantity": 1}
        ]
    """

    db = SessionLocal()

    try:
        if not items:
            return "No items provided for order."

        total_amount = 0
        order_items_data = []

        for order in items:

            item_name = str(order.get("item", "")).strip()
            quantity = order.get("quantity", 1)

            if not item_name:
                raise ValueError("Each order item must include a menu item name.")
            if isinstance(quantity, bool) or not isinstance(quantity, int) or quantity < 1 or quantity > 100:
                raise ValueError("Each item quantity must be an integer between 1 and 100.")

            menu_item = get_menu_item_by_name(db, item_name)

            if not menu_item:
                return f"Sorry, {item_name} is not available on the menu."

            if not menu_item.is_available:
                return f"{menu_item.item} is currently unavailable."

            price = menu_item.price
            tax_percent = menu_item.tax_percent

            subtotal = price * quantity
            tax = subtotal * tax_percent / 100
            total = subtotal + tax

            total_amount += total

            order_items_data.append(
                {
                    "menu_id": menu_item.menu_id,
                    "quantity": quantity,
                    "subtotal": subtotal,
                }
            )

        order_record = create_order(db, total_amount)

        if not order_record:
            raise OrderCreationException()

        for item in order_items_data:
            create_order_item(
                db,
                order_record.order_id,
                item["menu_id"],
                item["quantity"],
                item["subtotal"],
            )

        db.commit()
        db.refresh(order_record)
        item_summary = ", ".join(
            f"{entry['quantity']} x {order.get('item', 'item')}"
            for entry, order in zip(order_items_data, items)
        )
        return (
            f"Your order is confirmed!\n"
            f"Order ID: {order_record.order_id}\n"
            f"Items: {item_summary}\n"
            f"Total Amount (including tax): ₹{total_amount:.2f}"
        )

    except Exception as e:
        db.rollback()
        print("Error placing order:", e)
        log_error(e)
        raise OrderCreationException() from e
    finally:
        db.close()


@router.tool()
def check_order_status(order_id: str) -> str:
    """
    Check the status of a coffee order.

    Use this tool when a user asks about their order status.

    Args:
        order_id: The unique order ID provided when placing the order.
    """

    db = SessionLocal()

    try:
        order = get_order_status(db, order_id)

        if not order:
            raise OrderNotFoundException(order_id)

        return f"Your order status is: {order.order_status}"

    except OrderNotFoundException:
        raise
    except Exception as e:
        print("Error checking order status:", e)
        log_error(e)
        raise DatabaseException("Failed to check order status.") from e
    finally:
        db.close()