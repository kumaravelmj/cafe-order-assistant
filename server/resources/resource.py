from routes.mcp_route import router
from repository.database import SessionLocal
from repository.repository import get_menu_items
from utils.error_logger import log_error


@router.resource("cafe://menu")
def get_menu_resource() -> str:
    """
    Returns the full coffee shop menu as a plain text resource.
    The agent uses this for general menu questions.
    """
    db = SessionLocal()

    try:
        menu_items = get_menu_items(db)

        if not menu_items:
            return "Menu is currently empty."

        menu_text = "Coffee Shop Menu:\n"

        for item in menu_items:
            if item.is_available:
                menu_text += f"- {item.item} - {item.price}\n"

        return menu_text

    except Exception as e:
        log_error(e)
        return "Unable to load menu at this time."

    finally:
        db.close()



@router.resource("cafe://shop-info")
def get_shop_info_resource() -> str:
    """
    Returns the coffee shop's location and opening hours.
    The agent uses this when customers ask where we are or when we open.
    """
    return """
Bean & Brew Coffee Shop

Location:
  123, Navalur main road
  Chennai, Tamil Nadu - 600130
  Landmark: Next to Alphacity
Opening Hours:
  Monday to Friday : 7:00 AM - 9:00 PM
  Saturday : 8:00 AM - 10:00 PM
  Sunday : 9:00 AM - 8:00 PM

Contact:
  Phone : +91 9998899988
  Email : beanandbrew@gmail.com
"""