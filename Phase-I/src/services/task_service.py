"""Task service providing business logic for task operations."""
from typing import Optional

from models.task import Task
from services.task_repository import TaskRepository


class TaskService:
    """Service layer wrapping TaskRepository with business logic."""

    def __init__(self) -> None:
        """Initialize the task service with a new repository."""
        self._repository = TaskRepository()

    @property
    def repository(self) -> TaskRepository:
        """Access the underlying repository (for testing purposes)."""
        return self._repository

    def add_task(self, title: str, description: str = "") -> Task:
        """Add a new task.

        Args:
            title: The task title
            description: Optional task description

        Returns:
            The created Task
        """
        return self._repository.add(title, description)

    def list_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            List of all tasks
        """
        return self._repository.get_all()

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a task by ID.

        Args:
            task_id: The task identifier

        Returns:
            The Task if found, None otherwise
        """
        return self._repository.get(task_id)

    def update_task(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Optional[Task]:
        """Update a task.

        Args:
            task_id: The task identifier
            title: New title (optional)
            description: New description (optional)

        Returns:
            The updated Task if found, None otherwise
        """
        if title is None and description is None:
            return self._repository.get(task_id)
        return self._repository.update(task_id, title=title, description=description)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task.

        Args:
            task_id: The task identifier

        Returns:
            True if deleted, False if not found
        """
        return self._repository.delete(task_id)

    def complete_task(self, task_id: int) -> Optional[Task]:
        """Mark a task as complete.

        Args:
            task_id: The task identifier

        Returns:
            The updated Task if found, None otherwise
        """
        return self._repository.mark_complete(task_id)

    def incomplete_task(self, task_id: int) -> Optional[Task]:
        """Mark a task as incomplete.

        Args:
            task_id: The task identifier

        Returns:
            The updated Task if found, None otherwise
        """
        return self._repository.mark_incomplete(task_id)

    def task_count(self) -> int:
        """Get the total number of tasks.

        Returns:
            Task count
        """
        return self._repository.count()
