import inspect
from repository.error_repository import save_error_log


def log_error(exception):

    try:
        frame = inspect.currentframe().f_back
        file_name = frame.f_code.co_filename
        function_name = frame.f_code.co_name
        error_message = str(exception)
        print("Log from:",file_name,function_name)

        save_error_log(
            file_name=file_name,
            function_name=function_name,
            error_message=error_message,
        )

    except Exception as e:
        print("Logging failed:", e)