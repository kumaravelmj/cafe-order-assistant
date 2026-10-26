from repository.database import SessionLocal
from repository.schema.error_schema import ErrorLog


def save_error_log( error_message, file_name ,function_name ):

    db = SessionLocal()

    try:
        log = ErrorLog(
            file_name =file_name,
            function_name = function_name,
            error_message=error_message,
        )

        db.add(log)
        db.commit()

    except Exception as e:
        print("Failed to log error:", e)

    finally:
        db.close()