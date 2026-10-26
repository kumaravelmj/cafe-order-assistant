from utils.error_codes import ErrorCodes


class AppException(Exception):
    """
    Base exception for application
    """

    def __init__(self, message: str, error_code: str = ErrorCodes.INTERNAL_SERVER_ERROR):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class MenuNotFoundException(AppException):
    def __init__(self, item_name: str):
        super().__init__(
            message=f"Menu item '{item_name}' not found.",
            error_code=ErrorCodes.MENU_ITEM_NOT_FOUND
        )


class OrderNotFoundException(AppException):
    def __init__(self, order_id: str):
        super().__init__(
            message=f"Order '{order_id}' not found.",
            error_code=ErrorCodes.ORDER_NOT_FOUND
        )


class OrderCreationException(AppException):
    def __init__(self):
        super().__init__(
            message="Failed to create order.",
            error_code=ErrorCodes.ORDER_CREATION_FAILED
        )


class DatabaseException(AppException):
    def __init__(self, message="Database operation failed"):
        super().__init__(
            message=message,
            error_code=ErrorCodes.DATABASE_ERROR
        )


class AgentException(AppException):
    def __init__(self, message="Agent processing failed"):
        super().__init__(
            message=message,
            error_code=ErrorCodes.AGENT_ERROR
        )

class InvalidRequestException(AppException):  
    def __init__(self, message="Invalid request"):
        super().__init__(message=message, error_code=ErrorCodes.INVALID_REQUEST)

