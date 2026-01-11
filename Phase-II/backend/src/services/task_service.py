from typing import List, Optional
from sqlmodel import Session
import uuid
from src.models.task import Task
from src.services import task_repository

def list_tasks(session: Session, user_id: uuid.UUID) -> List[Task]:
    return task_repository.get_user_tasks(session, user_id)

def get_task(session: Session, task_id: int, user_id: uuid.UUID) -> Optional[Task]:
    return task_repository.get_task_by_id(session, task_id, user_id)

def add_task(session: Session, title: str, user_id: uuid.UUID, description: Optional[str] = None) -> Task:
    new_task = Task(title=title, description=description, user_id=user_id)
    return task_repository.create_task(session, new_task)

def update_task_status(session: Session, task_id: int, user_id: uuid.UUID, completed: Optional[bool] = None, title: Optional[str] = None, description: Optional[str] = None) -> Optional[Task]:
    db_task = task_repository.get_task_by_id(session, task_id, user_id)
    if not db_task:
        return None
    updates: dict = {}
    if completed is not None:
        updates["completed"] = completed
    if title is not None:
        updates["title"] = title
    if description is not None:
        updates["description"] = description
    return task_repository.update_task(session, db_task, updates)

def remove_task(session: Session, task_id: int, user_id: uuid.UUID) -> bool:
    db_task = task_repository.get_task_by_id(session, task_id, user_id)
    if not db_task:
        return False
    task_repository.delete_task(session, db_task)
    return True
