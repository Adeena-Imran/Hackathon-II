"""
Add Task MCP Tool for the AI Todo Chatbot
"""
from typing import Dict, Any
from ...mcp.server import mcp_server
from ...mcp.mcp_tool_service import create_mcp_task_service
from sqlmodel import Session


async def add_task_impl(title: str, user_id: str, description: str = None) -> Dict[str, Any]:
    """
    Implementation of the add_task MCP tool.
    """
    # This function would normally receive a session from the calling context
    # For now, we'll simulate the session being available
    # In a real implementation, this would come from the request context
    from ...database import get_session_direct

    # Get a session and create the service
    session_gen = get_session_direct()
    session = next(session_gen)

    try:
        service = create_mcp_task_service(session)
        result = await service.add_task(title, user_id, description)
        return result
    finally:
        session.close()


# Define the tool specification for OpenAI function calling format
ADD_TASK_TOOL_SPEC = {
    "type": "function",
    "function": {
        "name": "add_task",
        "description": "Add a new task to the user's todo list",
        "parameters": {
            "type": "object",
            "properties": {
                "title": {
                    "type": "string",
                    "description": "The title of the task to add"
                },
                "user_id": {
                    "type": "string",
                    "description": "The UUID of the user adding the task"
                },
                "description": {
                    "type": "string",
                    "description": "Optional description of the task"
                }
            },
            "required": ["title", "user_id"]
        }
    }
}


# Register the tool with the MCP server
def register_tool():
    """
    Register the add_task tool with the MCP server.
    """
    mcp_server.register_tool(
        name="add_task",
        func=add_task_impl,
        description="Add a new task to the user's todo list",
        parameters={
            "title": {"type": "string", "description": "The title of the task to add"},
            "user_id": {"type": "string", "description": "The UUID of the user adding the task"},
            "description": {"type": "string", "description": "Optional description of the task"}
        }
    )


# Register the tool when this module is imported
register_tool()