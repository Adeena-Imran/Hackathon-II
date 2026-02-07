"""
Update Task MCP Tool for the AI Todo Chatbot
"""
from typing import Dict, Any
from ...mcp.server import mcp_server
from ...mcp.mcp_tool_service import create_mcp_task_service
from sqlmodel import Session


async def update_task_impl(task_id: int, user_id: str, title: str = None, description: str = None, completed: bool = None) -> Dict[str, Any]:
    """
    Implementation of the update_task MCP tool.
    """
    # Get a session and create the service
    from ...database import get_session_direct

    session_gen = get_session_direct()
    session = next(session_gen)

    try:
        service = create_mcp_task_service(session)
        result = await service.update_task(task_id, user_id, title, description, completed)
        return result
    finally:
        session.close()


# Define the tool specification for OpenAI function calling format
UPDATE_TASK_TOOL_SPEC = {
    "type": "function",
    "function": {
        "name": "update_task",
        "description": "Update a task's properties",
        "parameters": {
            "type": "object",
            "properties": {
                "task_id": {
                    "type": "integer",
                    "description": "The ID of the task to update"
                },
                "user_id": {
                    "type": "string",
                    "description": "The UUID of the user updating the task"
                },
                "title": {
                    "type": "string",
                    "description": "The new title for the task (optional)"
                },
                "description": {
                    "type": "string",
                    "description": "The new description for the task (optional)"
                },
                "completed": {
                    "type": "boolean",
                    "description": "Whether the task is completed (optional)"
                }
            },
            "required": ["task_id", "user_id"]
        }
    }
}


# Register the tool with the MCP server
def register_tool():
    """
    Register the update_task tool with the MCP server.
    """
    mcp_server.register_tool(
        name="update_task",
        func=update_task_impl,
        description="Update a task's properties",
        parameters={
            "task_id": {"type": "integer", "description": "The ID of the task to update"},
            "user_id": {"type": "string", "description": "The UUID of the user updating the task"},
            "title": {"type": "string", "description": "The new title for the task (optional)"},
            "description": {"type": "string", "description": "The new description for the task (optional)"},
            "completed": {"type": "boolean", "description": "Whether the task is completed (optional)"}
        }
    )


# Register the tool when this module is imported
register_tool()