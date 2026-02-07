from fastapi import APIRouter
from . import chat, conversations

api_router = APIRouter()

# Include API routes
api_router.include_router(chat.router, prefix="/chat", tags=["chat"])
api_router.include_router(conversations.router, prefix="", tags=["conversations"])