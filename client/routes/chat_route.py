from fastapi import APIRouter, HTTPException
from service.chat_service import process_chat
from models.model import ChatRequest, ChatResponse
from utils.error_logger import log_error
from utils.custom_exception import AppException

router = APIRouter(prefix="/api/v1")


@router.post("/chat")
async def chat_endpoint(request: ChatRequest):

    try:
        response:ChatResponse=await process_chat(
            message=request.message,
            thread_id= request.unique_id,
        )
        return response
    
    
    except AppException as e:
        log_error(e)
        print("Chat route error:", e)
        status_code = 400 if e.error_code == "APP-400" else 500
        raise HTTPException(
            status_code=status_code,
            detail={
                "error_code": e.error_code,
                "error_message": e.message,
                "user_query": request.message,
            },
        ) from e