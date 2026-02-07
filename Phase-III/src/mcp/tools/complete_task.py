"""
Complete Task MCP Tool for the AI Todo Chatbot
"""
from typing import Dict, Any
from ...mcp.server import mcp_server
from ...mcp.mcp_tool_service import create_mcp_task_service
from sqlmodel import Session


async def complete_task_impl(task_id: int, user_id: str) -> Dict[str, Any]:
    """
    Implementation of the complete_task MCP tool.
    """
    # Get a session and create the service
    from ...database import get_session_direct

    session_gen = get_session_direct()
    session = next(session_gen)

    try:
        service = create_mcp_task_service(session)
        result = await service.complete_task(task_id, user_id)
        return result
    finally:
        session.close()


# Define the tool specification for OpenAI function calling format
COMPLETE_TASK_TOOL_SPEC = {
    "type": "function",
    "function": {
        "name": "complete_task",
        "description": "Mark a task as complete",
        "parameters": {
            "type": "object",
            "properties": {
                "task_id": {
                    "type": "integer",
                    "description": "The ID of the task to mark as complete"
                },
                "user_id": {
                    "type": "string",
                    "description": "The UUID of the user completing the task"
                }
            },
            "required": ["task_id", "user_id"]
        }
    }
}


# Register the tool with the MCP server
def register_tool():
    """
    Register the complete_task tool with the MCP server.
    """
    mcp_server.register_tool(
        name="complete_task",
        func=complete_task_impl,
        description="Mark a task as complete",
        parameters={
            "task_id": {"type": "integer", "description": "The ID of the task to mark as complete"},
            "user_id": {"type": "string", "description": "The UUID of the user completing the task"}
        }
    )


# Register the tool when this module is imported
register_tool()