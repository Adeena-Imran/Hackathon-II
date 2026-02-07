from fastapi import APIRouter
from src.api.v1 import auth, tasks, chat

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(tasks.router, prefix="/tasks", tags=["tasks"])
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])

@api_router.get("/health")
async def health_check():
    return {"status": "ok", "version": "v1"}
