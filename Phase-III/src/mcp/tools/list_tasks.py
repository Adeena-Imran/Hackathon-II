"""
List Tasks MCP Tool for the AI Todo Chatbot
"""
from typing import Dict, Any
from ...mcp.server import mcp_server
from ...mcp.mcp_tool_service import create_mcp_task_service
from sqlmodel import Session


async def list_tasks_impl(user_id: str, status: str = "all") -> Dict[str, Any]:
    """
    Implementation of the list_tasks MCP tool.
    """
    # Get a session and create the service
    from ...database import get_session_direct

    session_gen = get_session_direct()
    session = next(session_gen)

    try:
        service = create_mcp_task_service(session)
        result = await service.list_tasks(user_id, status)
        return result
    finally:
        session.close()


# Define the tool specification for OpenAI function calling format
LIST_TASKS_TOOL_SPEC = {
    "type": "function",
    "function": {
        "name": "list_tasks",
        "description": "List all tasks for the user, with optional filtering by completion status",
        "parameters": {
            "type": "object",
            "properties": {
                "user_id": {
                    "type": "string",
                    "description": "The UUID of the user whose tasks to list"
                },
                "status": {
                    "type": "string",
                    "enum": ["all", "pending", "completed"],
                    "description": "Filter tasks by status (all, pending, or completed)",
                    "default": "all"
                }
            },
            "required": ["user_id"]
        }
    }
}


# Register the tool with the MCP server
def register_tool():
    """
    Register the list_tasks tool with the MCP server.
    """
    mcp_server.register_tool(
        name="list_tasks",
        func=list_tasks_impl,
        description="List all tasks for the user, with optional filtering by completion status",
        parameters={
            "user_id": {"type": "string", "description": "The UUID of the user whose tasks to list"},
            "status": {
                "type": "string",
                "enum": ["all", "pending", "completed"],
                "description": "Filter tasks by status (all, pending, or completed)",
                "default": "all"
            }
        }
    )


# Register the tool when this module is imported
register_tool()