from typing import Optional
from sqlmodel import SQLModel, Field
import uuid
from datetime import datetime
from sqlmodel import Relationship

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    description: Optional[str] = None
    completed: bool = Field(default=False)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    user_id: uuid.UUID = Field(foreign_key="user.id")

    # Relationship back to user
    owner: Optional["User"] = Relationship(back_populates="tasks")
