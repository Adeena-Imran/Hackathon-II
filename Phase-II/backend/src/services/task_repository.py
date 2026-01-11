from typing import List, Optional
from sqlmodel import Session, select
from src.models.task import Task
import uuid
from datetime import datetime

def get_user_tasks(session: Session, user_id: uuid.UUID) -> List[Task]:
    statement = select(Task).where(Task.user_id == user_id)
    return session.exec(statement).all()

def get_task_by_id(session: Session, task_id: int, user_id: uuid.UUID) -> Optional[Task]:
    statement = select(Task).where(Task.id == task_id, Task.user_id == user_id)
    return session.exec(statement).first()

def create_task(session: Session, task: Task) -> Task:
    session.add(task)
    session.commit()
    session.refresh(task)
    return task

def update_task(session: Session, db_task: Task, updates: dict) -> Task:
    for key, value in updates.items():
        setattr(db_task, key, value)
    db_task.updated_at = datetime.utcnow()
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

def delete_task(session: Session, db_task: Task):
    session.delete(db_task)
    session.commit()
