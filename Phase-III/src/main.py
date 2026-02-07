from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.api.v1.router import api_router
from src.database import init_db

# Import models to register them with SQLModel for table creation
from src.models.conversation import Conversation
from src.models.message import Message
from src.models.task import Task

app = FastAPI(title="AI Todo Chatbot API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

# Include API routes
app.include_router(api_router, prefix="/v1")

@app.get("/")
async def root():
    return {"message": "AI Todo Chatbot API - Phase III"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "v1", "service": "ai-todo-chatbot"}