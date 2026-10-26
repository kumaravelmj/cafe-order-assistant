from sqlalchemy import Column, String, DateTime, Text
from datetime import datetime
import uuid
from repository.schema.schema import Base


class ErrorLog(Base):

    __tablename__ = "error_logs"

    error_id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    file_name = Column(String)
    function_name = Column(String)
    error_message = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)