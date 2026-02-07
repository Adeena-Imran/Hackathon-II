import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from uuid import uuid4
import sys
from pathlib import Path

# Add the src directory to the path so we can import modules
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool
from src.mcp.server import MCPServer
from src.mcp.mcp_tool_service import MCPTaskService


@pytest.fixture(name="session")
def session_fixture():
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(bind=engine)
    with Session(engine) as session:
        yield session


@pytest.fixture(name="mcp_server_instance")
def mcp_server_fixture():
    # Create a fresh MCP server for each test
    server = MCPServer()
    yield server


def test_mcp_server_initialization(mcp_server_instance):
    """Test that MCP server initializes with no tools."""
    assert len(mcp_server_instance.tools) == 0


def test_mcp_server_register_tool(mcp_server_instance):
    """Test registering a tool with the MCP server."""
    async def sample_tool(x: int, y: int) -> int:
        return x + y

    mcp_server_instance.register_tool(
        name="sample_tool",
        func=sample_tool,
        description="A sample tool for testing",
        parameters={
            "x": {"type": "integer", "description": "First number"},
            "y": {"type": "integer", "description": "Second number"}
        }
    )

    assert "sample_tool" in mcp_server_instance.tools
    assert mcp_server_instance.tools["sample_tool"]["description"] == "A sample tool for testing"


@pytest.mark.asyncio
async def test_mcp_server_call_tool(mcp_server_instance):
    """Test calling a registered tool."""
    async def sample_tool(x: int, y: int) -> int:
        return x + y

    mcp_server_instance.register_tool(
        name="sample_tool",
        func=sample_tool,
        description="A sample tool for testing",
        parameters={
            "x": {"type": "integer", "description": "First number"},
            "y": {"type": "integer", "description": "Second number"}
        }
    )

    result = await mcp_server_instance.call_tool("sample_tool", {"x": 5, "y": 3})

    assert result["success"] is True
    assert result["result"] == 8


@pytest.mark.asyncio
async def test_mcp_server_call_nonexistent_tool(mcp_server_instance):
    """Test calling a non-existent tool."""
    # Note: Our implementation raises ValueError instead of returning an error dict
    with pytest.raises(ValueError, match="Tool 'nonexistent_tool' not found"):
        await mcp_server_instance.call_tool("nonexistent_tool", {})


@pytest.mark.asyncio
async def test_mcp_server_call_tool_error(mcp_server_instance):
    """Test calling a tool that raises an exception."""
    async def error_tool():
        raise ValueError("Test error")

    mcp_server_instance.register_tool(
        name="error_tool",
        func=error_tool,
        description="A tool that raises an error",
        parameters={}
    )

    result = await mcp_server_instance.call_tool("error_tool", {})

    assert result["success"] is False
    assert "Test error" in result["error"]


def test_mcp_tool_service_initialization(session):
    """Test initializing the MCP tool service."""
    service = MCPTaskService(session)

    assert service.session == session


@pytest.mark.asyncio
async def test_mcp_tool_service_add_task_success(session):
    """Test adding a task using the MCP tool service."""
    service = MCPTaskService(session)

    user_id = str(uuid4())
    title = "Test Task"
    description = "Test Description"

    result = await service.add_task(title, user_id, description)

    assert result["success"] is True
    assert result["task_id"] is not None
    assert result["title"] == title
    assert f"Task '{title}' added successfully" in result["message"]


@pytest.mark.asyncio
async def test_mcp_tool_service_add_task_missing_params(session):
    """Test adding a task with missing parameters."""
    service = MCPTaskService(session)

    # Test with invalid user ID
    result = await service.add_task("Test Task", "invalid-uuid")

    assert result["success"] is False


@pytest.mark.asyncio
async def test_mcp_tool_service_list_tasks(session):
    """Test listing tasks using the MCP tool service."""
    service = MCPTaskService(session)

    user_id = str(uuid4())

    # Add a few tasks first
    await service.add_task("Task 1", user_id, "First task")
    await service.add_task("Task 2", user_id, "Second task")

    # List all tasks
    result = await service.list_tasks(user_id)

    assert result["success"] is True
    assert result["count"] == 2
    assert len(result["tasks"]) == 2

    # List pending tasks (should be all since none are completed)
    result = await service.list_tasks(user_id, status="pending")
    assert result["success"] is True
    assert result["count"] == 2

    # List completed tasks (should be none initially)
    result = await service.list_tasks(user_id, status="completed")
    assert result["success"] is True
    assert result["count"] == 0


@pytest.mark.asyncio
async def test_mcp_tool_service_complete_task(session):
    """Test completing a task using the MCP tool service."""
    service = MCPTaskService(session)

    user_id = str(uuid4())

    # Add a task first
    add_result = await service.add_task("Test Task", user_id)
    task_id = add_result["task_id"]

    # Complete the task
    result = await service.complete_task(task_id, user_id)

    assert result["success"] is True
    assert result["task_id"] == task_id
    assert result["completed"] is True
    assert f"Task 'Test Task' marked as complete" in result["message"]


@pytest.mark.asyncio
async def test_mcp_tool_service_complete_nonexistent_task(session):
    """Test completing a non-existent task."""
    service = MCPTaskService(session)

    user_id = str(uuid4())
    nonexistent_task_id = 9999

    result = await service.complete_task(nonexistent_task_id, user_id)

    assert result["success"] is False
    assert "Task not found or unauthorized" in result["message"]


@pytest.mark.asyncio
async def test_mcp_tool_service_delete_task(session):
    """Test deleting a task using the MCP tool service."""
    service = MCPTaskService(session)

    user_id = str(uuid4())

    # Add a task first
    add_result = await service.add_task("Test Task", user_id)
    task_id = add_result["task_id"]

    # Verify the task exists
    list_result = await service.list_tasks(user_id)
    assert list_result["count"] == 1

    # Delete the task
    result = await service.delete_task(task_id, user_id)

    assert result["success"] is True
    assert result["task_id"] == task_id
    assert f"Task with ID {task_id} deleted successfully" in result["message"]

    # Verify the task is gone
    list_result_after = await service.list_tasks(user_id)
    assert list_result_after["count"] == 0


@pytest.mark.asyncio
async def test_mcp_tool_service_update_task(session):
    """Test updating a task using the MCP tool service."""
    service = MCPTaskService(session)

    user_id = str(uuid4())

    # Add a task first
    add_result = await service.add_task("Original Task", user_id, "Original Description")
    task_id = add_result["task_id"]

    # Update the task
    new_title = "Updated Task"
    new_description = "Updated Description"
    result = await service.update_task(
        task_id, user_id,
        title=new_title,
        description=new_description,
        completed=True
    )

    assert result["success"] is True
    assert result["task_id"] == task_id
    assert result["title"] == new_title
    assert result["description"] == new_description
    assert result["completed"] is True
    assert f"Task '{new_title}' updated successfully" in result["message"]


@pytest.mark.asyncio
async def test_mcp_tool_service_cross_user_isolation(session):
    """Test that users cannot access each other's tasks."""
    service = MCPTaskService(session)

    user1_id = str(uuid4())
    user2_id = str(uuid4())

    # Add a task for user 1
    add_result = await service.add_task("User 1 Task", user1_id)
    task_id = add_result["task_id"]

    # User 2 should not be able to complete user 1's task
    result = await service.complete_task(task_id, user2_id)

    assert result["success"] is False
    assert "Task not found or unauthorized" in result["message"]

    # User 1 should still be able to access their task
    result = await service.complete_task(task_id, user1_id)
    assert result["success"] is True
    assert result["task_id"] == task_id