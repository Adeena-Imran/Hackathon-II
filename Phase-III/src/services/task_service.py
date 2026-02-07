from typing import List, Optional
from sqlmodel import Session, select
from ..models.task import Task, TaskCreate, TaskUpdate
import uuid


def create_task(session: Session, task_data: TaskCreate) -> Task:
    """
    Create a new task for a specific user.
    """
    task = Task(
        title=task_data.title,
        description=task_data.description,
        user_id=task_data.user_id
    )
    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def get_task_by_id(session: Session, task_id: int, user_id: uuid.UUID) -> Optional[Task]:
    """
    Get a task by ID for a specific user.
    """
    statement = select(Task).where(
        Task.id == task_id,
        Task.user_id == user_id
    )
    return session.exec(statement).first()


def get_tasks_by_user(session: Session, user_id: uuid.UUID) -> List[Task]:
    """
    Get all tasks for a specific user.
    """
    statement = select(Task).where(Task.user_id == user_id)
    results = session.exec(statement).all()
    return results


def get_completed_tasks_by_user(session: Session, user_id: uuid.UUID) -> List[Task]:
    """
    Get all completed tasks for a specific user.
    """
    statement = select(Task).where(
        Task.user_id == user_id,
        Task.completed == True
    )
    results = session.exec(statement).all()
    return results


def get_pending_tasks_by_user(session: Session, user_id: uuid.UUID) -> List[Task]:
    """
    Get all pending tasks for a specific user.
    """
    statement = select(Task).where(
        Task.user_id == user_id,
        Task.completed == False
    )
    results = session.exec(statement).all()
    return results


def update_task(session: Session, task_id: int, user_id: uuid.UUID, task_update: TaskUpdate) -> Optional[Task]:
    """
    Update a task for a specific user.
    """
    task = get_task_by_id(session, task_id, user_id)
    if not task:
        return None

    # Update only the fields that are provided
    if task_update.title is not None:
        task.title = task_update.title
    if task_update.description is not None:
        task.description = task_update.description
    if task_update.completed is not None:
        task.completed = task_update.completed

    session.add(task)
    session.commit()
    session.refresh(task)
    return task


def delete_task(session: Session, task_id: int, user_id: uuid.UUID) -> bool:
    """
    Delete a task for a specific user.
    """
    task = get_task_by_id(session, task_id, user_id)
    if task:
        session.delete(task)
        session.commit()
        return True
    return False


def mark_task_completed(session: Session, task_id: int, user_id: uuid.UUID) -> Optional[Task]:
    """
    Mark a task as completed for a specific user.
    """
    task = get_task_by_id(session, task_id, user_id)
    if task:
        task.completed = True
        session.add(task)
        session.commit()
        session.refresh(task)
    return task


def mark_task_incomplete(session: Session, task_id: int, user_id: uuid.UUID) -> Optional[Task]:
    """
    Mark a task as incomplete for a specific user.
    """
    task = get_task_by_id(session, task_id, user_id)
    if task:
        task.completed = False
        session.add(task)
        session.commit()
        session.refresh(task)
    return task