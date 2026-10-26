from pydantic import BaseModel, Field, StringConstraints
from typing import Annotated
from typing import List, Optional

class ChatRequest(BaseModel):
    message: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=4000)]
    unique_id: Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=200)]


class ChatResponse(BaseModel):
    status_code: int
    user_query: str 
    response: str  

class ErrorResponse(BaseModel): 
    success: bool = False
    error_code: str
    error_message: str
    user_query: Optional[str] = None


class OrderItem(BaseModel):
    item: str = Field(description="Coffee item name")
    quantity: int = Field(gt=0, le=100, description="Quantity ordered")


class OrderRequest(BaseModel):

    items: List[OrderItem]