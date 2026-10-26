class ErrorCodes:
    """
    Centralized application error codes
    """

    # Generic errors
    INTERNAL_SERVER_ERROR = "APP-500"
    INVALID_REQUEST = "APP-400"

    # Menu errors
    MENU_ITEM_NOT_FOUND = "MENU-404"
    MENU_UNAVAILABLE = "MENU-503"

    # Order errors
    ORDER_NOT_FOUND = "ORDER-404"
    ORDER_CREATION_FAILED = "ORDER-500"

    # Database errors
    DATABASE_ERROR = "DB-500"

    # Agent errors
    AGENT_ERROR = "AGENT-500"