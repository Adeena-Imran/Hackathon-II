from typing import Optional, Dict, Any
from sqlmodel import SQLModel, Field, Relationship
import uuid
from datetime import datetime
from sqlalchemy import JSON, Index, Column


class Message(SQLModel, table=True):
    """
    Represents a single message in a conversation (either from user or assistant).
    """
    __table_args__ = (
        Index('idx_message_conversation_id', 'conversation_id'),
        Index('idx_message_user_id', 'user_id'),
        Index('idx_message_conversation_user', 'conversation_id', 'user_id'),
        Index('idx_message_timestamp', 'timestamp'),
    )

    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: uuid.UUID = Field(sa_column_kwargs={"nullable": False})  # Store UUID directly
    conversation_id: int = Field(foreign_key="conversation.id")
    role: str = Field(regex="^(user|assistant)$")  # Enum: "user" or "assistant"
    content: str = Field(max_length=5000)  # Text content of the message
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    tool_calls: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))
    tool_responses: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))

    # Relationship to conversation
    conversation: "Conversation" = Relationship(back_populates="messages")


class MessageRead(SQLModel):
    id: int
    user_id: uuid.UUID
    conversation_id: int
    role: str
    content: str
    timestamp: datetime
    tool_calls: Optional[Dict[str, Any]]
    tool_responses: Optional[Dict[str, Any]]


class MessageCreate(SQLModel):
    conversation_id: int
    role: str
    content: str
    user_id: uuid.UUID
    tool_calls: Optional[Dict[str, Any]] = None
    tool_responses: Optional[Dict[str, Any]] = None