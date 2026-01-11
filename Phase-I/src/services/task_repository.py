"""Task repository for in-memory task storage."""
from typing import Optional

from models.task import Task


class TaskRepository:
    """Manages task storage in memory.

    Provides CRUD operations for tasks with automatic ID generation.
    All data persists only for the duration of a single program session.
    """

    def __init__(self) -> None:
        """Initialize an empty task repository."""
        self._tasks: dict[int, Task] = {}
        self._next_id: int = 1

    def add(self, title: str, description: str = "") -> Task:
        """Add a new task with the given title and optional description.

        Args:
            title: The task title (required)
            description: Optional task description

        Returns:
            The newly created Task
        """
        task = Task(id=self._next_id, title=title, description=description)
        self._tasks[task.id] = task
        self._next_id += 1
        return task

    def get(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            The Task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def get_all(self) -> list[Task]:
        """Retrieve all tasks.

        Returns:
            List of all tasks ordered by ID
        """
        return sorted(self._tasks.values(), key=lambda t: t.id)

    def update(
        self,
        task_id: int,
        title: Optional[str] = None,
        description: Optional[str] = None,
    ) -> Optional[Task]:
        """Update a task's title and/or description.

        Args:
            task_id: The unique identifier of the task
            title: New title (if provided)
            description: New description (if provided)

        Returns:
            The updated Task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task is None:
            return None

        if title is not None:
            task.title = title.strip()
        if description is not None:
            task.description = description

        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The unique identifier of the task

        Returns:
            True if the task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: int) -> Optional[Task]:
        """Mark a task as complete.

        Args:
            task_id: The unique identifier of the task

        Returns:
            The updated Task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task is None:
            return None
        task.completed = True
        return task

    def mark_incomplete(self, task_id: int) -> Optional[Task]:
        """Mark a task as incomplete.

        Args:
            task_id: The unique identifier of the task

        Returns:
            The updated Task if found, None otherwise
        """
        task = self._tasks.get(task_id)
        if task is None:
            return None
        task.completed = False
        return task

    def count(self) -> int:
        """Return the total number of tasks.

        Returns:
            The task count
        """
        return len(self._tasks)

    def clear(self) -> None:
        """Remove all tasks from the repository."""
        self._tasks.clear()
        self._next_id = 1
