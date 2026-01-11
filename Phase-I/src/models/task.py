"""Task model for the todo application."""
from dataclasses import dataclass


@dataclass
class Task:
    """Represents a single todo task stored in memory.

    Attributes:
        id: Unique identifier for the task (auto-generated)
        title: Required title describing the task
        description: Optional additional details about the task
        completed: Whether the task has been completed
    """
    id: int
    title: str
    description: str = ""
    completed: bool = False

    def __post_init__(self) -> None:
        """Validate task attributes after initialization."""
        if not isinstance(self.id, int):
            raise TypeError("Task id must be an integer")
        if self.id < 1:
            raise ValueError("Task id must be a positive integer")

        if not isinstance(self.title, str):
            raise TypeError("Task title must be a string")
        if not self.title.strip():
            raise ValueError("Task title cannot be empty")
        self.title = self.title.strip()
        if len(self.title) > 256:
            raise ValueError("Task title cannot exceed 256 characters")

        if not isinstance(self.description, str):
            raise TypeError("Task description must be a string")
        if len(self.description) > 1000:
            raise ValueError("Task description cannot exceed 1000 characters")

        if not isinstance(self.completed, bool):
            raise TypeError("Task completed status must be a boolean")

    def __repr__(self) -> str:
        """Return a string representation of the task."""
        status = "X" if self.completed else " "
        return f"Task(id={self.id}, title='{self.title}', completed={self.completed})"
