"""
Delete Task MCP Tool for the AI Todo Chatbot
"""
from typing import Dict, Any
from ...mcp.server import mcp_server
from ...mcp.mcp_tool_service import create_mcp_task_service
from sqlmodel import Session


async def delete_task_impl(task_id: int, user_id: str) -> Dict[str, Any]:
    """
    Implementation of the delete_task MCP tool.
    """
    # Get a session and create the service
    from ...database import get_session_direct

    session_gen = get_session_direct()
    session = next(session_gen)

    try:
        service = create_mcp_task_service(session)
        result = await service.delete_task(task_id, user_id)
        return result
    finally:
        session.close()


# Define the tool specification for OpenAI function calling format
DELETE_TASK_TOOL_SPEC = {
    "type": "function",
    "function": {
        "name": "delete_task",
        "description": "Delete a task from the user's todo list",
        "parameters": {
            "type": "object",
            "properties": {
                "task_id": {
                    "type": "integer",
                    "description": "The ID of the task to delete"
                },
                "user_id": {
                    "type": "string",
                    "description": "The UUID of the user deleting the task"
                }
            },
            "required": ["task_id", "user_id"]
        }
    }
}


# Register the tool with the MCP server
def register_tool():
    """
    Register the delete_task tool with the MCP server.
    """
    mcp_server.register_tool(
        name="delete_task",
        func=delete_task_impl,
        description="Delete a task from the user's todo list",
        parameters={
            "task_id": {"type": "integer", "description": "The ID of the task to delete"},
            "user_id": {"type": "string", "description": "The UUID of the user deleting the task"}
        }
    )


# Register the tool when this module is imported
register_tool()