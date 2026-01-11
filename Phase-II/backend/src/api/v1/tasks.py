from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session
from typing import List, Optional
from pydantic import BaseModel
import uuid
from src.database import get_session
from src.services import task_service
from src.api.middleware import verify_jwt

router = APIRouter()

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None

class TaskUpdate(BaseModel):
    completed: Optional[bool] = None
    title: Optional[str] = None
    description: Optional[str] = None

class TaskRead(BaseModel):
    id: int
    title: str
    description: Optional[str]
    completed: bool
    user_id: uuid.UUID

@router.get("/", response_model=List[TaskRead], dependencies=[Depends(verify_jwt)])
async def get_tasks(request: Request, session: Session = Depends(get_session)):
    user_id = uuid.UUID(request.state.user_id)
    return task_service.list_tasks(session, user_id)

@router.post("/", response_model=TaskRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(verify_jwt)])
async def create_task(request: Request, task_data: TaskCreate, session: Session = Depends(get_session)):
    user_id = uuid.UUID(request.state.user_id)
    return task_service.add_task(session, task_data.title, user_id, task_data.description)

@router.patch("/{task_id}", response_model=TaskRead, dependencies=[Depends(verify_jwt)])
async def update_task(request: Request, task_id: int, task_data: TaskUpdate, session: Session = Depends(get_session)):
    user_id = uuid.UUID(request.state.user_id)
    updated_task = task_service.update_task_status(
        session, task_id, user_id,
        completed=task_data.completed,
        title=task_data.title,
        description=task_data.description
    )
    if not updated_task:
        raise HTTPException(status_code=404, detail="Task not found or unauthorized")
    return updated_task

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT, dependencies=[Depends(verify_jwt)])
async def delete_task(request: Request, task_id: int, session: Session = Depends(get_session)):
    user_id = uuid.UUID(request.state.user_id)
    success = task_service.remove_task(session, task_id, user_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found or unauthorized")
    return None
