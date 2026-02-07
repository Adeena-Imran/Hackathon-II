from typing import Optional
from sqlmodel import SQLModel, Field
import uuid
from datetime import datetime
from sqlmodel import Relationship


class Task(SQLModel, table=True):
    """
    Represents a todo item assigned to a user.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    description: Optional[str] = None
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    user_id: uuid.UUID = Field(foreign_key="user.id")


class TaskRead(SQLModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    user_id: uuid.UUID


class TaskCreate(SQLModel):
    title: str
    description: Optional[str] = None
    user_id: uuid.UUID


class TaskUpdate(SQLModel):
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None