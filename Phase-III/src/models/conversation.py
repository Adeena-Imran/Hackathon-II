from typing import Optional
from sqlmodel import SQLModel, Field, Relationship
import uuid
from datetime import datetime
from sqlalchemy import Index


class Conversation(SQLModel, table=True):
    """
    Represents a single chat session between a user and the AI assistant.
    """
    __table_args__ = (
        Index('idx_conversation_user_id', 'user_id'),
        Index('idx_conversation_updated_at', 'updated_at'),
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: uuid.UUID = Field(sa_column_kwargs={"nullable": False})  # Store UUID directly
    title: Optional[str] = Field(default=None, max_length=200)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    # Relationship to messages (to be defined)
    messages: list["Message"] = Relationship(back_populates="conversation")


class ConversationRead(SQLModel):
    id: int
    user_id: uuid.UUID
    title: Optional[str]
    created_at: datetime
    updated_at: datetime


class ConversationCreate(SQLModel):
    title: Optional[str] = None
    user_id: uuid.UUID


def generate_conversation_title(first_message: str) -> str:
    """
    Generate a conversation title based on the first message.
    """
    # Take the first 50 characters of the first message and add ellipsis if needed
    title = first_message.strip()
    if len(title) > 50:
        title = title[:47] + "..."
    elif not title:
        title = "Untitled Conversation"
    return title