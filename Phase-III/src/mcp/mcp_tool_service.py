"""
MCP Tool Service to bridge MCP tools with database operations for the AI Todo Chatbot
"""
from typing import Dict, Any, List
from sqlmodel import Session
from ..services.task_service import (
    create_task, get_tasks_by_user, get_task_by_id,
    update_task, delete_task, mark_task_completed,
    mark_task_incomplete, get_completed_tasks_by_user,
    get_pending_tasks_by_user
)
from ..models.task import TaskCreate, TaskUpdate


class MCPTaskService:
    """
    Service class to handle MCP tool operations for tasks.
    """

    def __init__(self, session: Session):
        self.session = session

    async def add_task(self, title: str, user_id: str, description: str = None) -> Dict[str, Any]:
        """
        MCP tool to add a new task.
        """
        try:
            from uuid import UUID
            user_uuid = UUID(user_id)

            task_data = TaskCreate(
                title=title,
                description=description,
                user_id=user_uuid
            )
            task = create_task(self.session, task_data)

            return {
                "success": True,
                "task_id": task.id,
                "title": task.title,
                "message": f"Task '{task.title}' added successfully"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to add task: {str(e)}"
            }

    async def list_tasks(self, user_id: str, status: str = None) -> Dict[str, Any]:
        """
        MCP tool to list tasks for a user.
        Status can be 'all', 'pending', or 'completed'.
        """
        try:
            from uuid import UUID
            user_uuid = UUID(user_id)

            if status == "completed":
                tasks = get_completed_tasks_by_user(self.session, user_uuid)
            elif status == "pending":
                tasks = get_pending_tasks_by_user(self.session, user_uuid)
            else:  # all or default
                tasks = get_tasks_by_user(self.session, user_uuid)

            task_list = []
            for task in tasks:
                task_list.append({
                    "id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed
                })

            return {
                "success": True,
                "tasks": task_list,
                "count": len(task_list),
                "message": f"Found {len(task_list)} tasks"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to list tasks: {str(e)}"
            }

    async def complete_task(self, task_id: int, user_id: str) -> Dict[str, Any]:
        """
        MCP tool to mark a task as complete.
        """
        try:
            from uuid import UUID
            user_uuid = UUID(user_id)

            task = mark_task_completed(self.session, task_id, user_uuid)
            if task:
                return {
                    "success": True,
                    "task_id": task.id,
                    "title": task.title,
                    "completed": task.completed,
                    "message": f"Task '{task.title}' marked as complete"
                }
            else:
                return {
                    "success": False,
                    "error": "Task not found or unauthorized",
                    "message": f"Task with ID {task_id} not found or you don't have permission to modify it"
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to complete task: {str(e)}"
            }

    async def delete_task(self, task_id: int, user_id: str) -> Dict[str, Any]:
        """
        MCP tool to delete a task.
        """
        try:
            from uuid import UUID
            user_uuid = UUID(user_id)

            success = delete_task(self.session, task_id, user_uuid)
            if success:
                return {
                    "success": True,
                    "task_id": task_id,
                    "message": f"Task with ID {task_id} deleted successfully"
                }
            else:
                return {
                    "success": False,
                    "error": "Task not found or unauthorized",
                    "message": f"Task with ID {task_id} not found or you don't have permission to delete it"
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to delete task: {str(e)}"
            }

    async def update_task(self, task_id: int, user_id: str, title: str = None, description: str = None, completed: bool = None) -> Dict[str, Any]:
        """
        MCP tool to update a task.
        """
        try:
            from uuid import UUID
            user_uuid = UUID(user_id)

            # Prepare update data
            update_data = TaskUpdate()
            if title is not None:
                update_data.title = title
            if description is not None:
                update_data.description = description
            if completed is not None:
                update_data.completed = completed

            task = update_task(self.session, task_id, user_uuid, update_data)
            if task:
                return {
                    "success": True,
                    "task_id": task.id,
                    "title": task.title,
                    "description": task.description,
                    "completed": task.completed,
                    "message": f"Task '{task.title}' updated successfully"
                }
            else:
                return {
                    "success": False,
                    "error": "Task not found or unauthorized",
                    "message": f"Task with ID {task_id} not found or you don't have permission to modify it"
                }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "message": f"Failed to update task: {str(e)}"
            }


# Convenience function to create the service
def create_mcp_task_service(session: Session) -> MCPTaskService:
    """
    Create an instance of MCPTaskService.
    """
    return MCPTaskService(session)