import inspect


def log_error(exception):

    try:
        frame = inspect.currentframe().f_back
        file_name = frame.f_code.co_filename
        function_name = frame.f_code.co_name
        error_message = str(exception)

        print("Client Error")
        print("File: ",file_name)
        print("Function: ",function_name)
        print("Error: ",error_message)

    except Exception as e:
        print("Logging failed:", e)