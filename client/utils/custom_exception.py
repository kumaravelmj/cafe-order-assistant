from utils.error_codes import ErrorCodes


class AppException(Exception):

    def __init__(self, message: str, error_code: str = ErrorCodes.INTERNAL_SERVER_ERROR):
        self.message = message
        self.error_code = error_code
        super().__init__(self.message)


class AgentException(AppException):
    def __init__(self, message="Agent processing failed"):
        super().__init__(
            message=message,
            error_code=ErrorCodes.AGENT_ERROR
        )

