from agents.agents import invoke_agent
from utils.custom_exception import AppException
from utils.error_logger import log_error
from models.model import ChatResponse

async def process_chat(message: str, thread_id:str):
    try:

        response = await invoke_agent(message,thread_id)
        print(response)
        return ChatResponse(
            status_code=200,
            user_query=message,
            response=response
        )

    
    except Exception as e:
        log_error(e)
        print("Error:",e)
        raise AppException("Service Failed")

       