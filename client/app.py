from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from routes.chat_route import router as chat_router
import uvicorn

app = FastAPI(
    title="Bean & Brew Coffee Chatbot",
    description="AI powered coffee shop assistant",
    version="1.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[origin.strip() for origin in os.getenv("CORS_ORIGINS", "*").split(",") if origin.strip()],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router)


@app.get("/health", tags=["health"])
def health_check():
    return {"status": "ok"}

if __name__ == "__main__":
 
    uvicorn.run(
        "app:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8090")),
        reload=os.getenv("ENV", "development").lower() != "production",
        log_level="info"
    )



