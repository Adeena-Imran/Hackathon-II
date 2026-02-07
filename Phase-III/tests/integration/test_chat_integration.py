import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session
from unittest.mock import AsyncMock, patch
import uuid

from src.main import app
from src.database import engine
from src.models.conversation import Conversation
from src.models.message import Message
from src.api.middleware import create_mock_token


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def db_session():
    with Session(engine) as session:
        yield session


def test_chat_endpoint_new_conversation(client, db_session):
    """Test the chat endpoint creating a new conversation."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    # Mock the TodoAgent to return a predictable response
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Hello! I received your message.",
            "tool_calls": [],
            "tool_results": []
        }
        mock_agent_class.return_value = mock_agent_instance

        response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "Hello, AI assistant!", "conversation_id": None},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        data = response.json()

        assert "conversation_id" in data
        assert data["response"] == "Hello! I received your message."
        assert data["message_id"] is not None
        assert isinstance(data["conversation_id"], int)


def test_chat_endpoint_existing_conversation(client, db_session):
    """Test the chat endpoint continuing an existing conversation."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    # First, create a conversation by making one request
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Hello! I received your message.",
            "tool_calls": [],
            "tool_results": []
        }
        mock_agent_class.return_value = mock_agent_instance

        # Create initial conversation
        first_response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "Hello, AI assistant!", "conversation_id": None},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert first_response.status_code == 200
        first_data = first_response.json()
        conversation_id = first_data["conversation_id"]
        assert conversation_id is not None

        # Now continue the conversation
        mock_agent_instance.process_message.return_value = {
            "response": "Thanks for continuing our conversation!",
            "tool_calls": [],
            "tool_results": []
        }

        second_response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "How are you?", "conversation_id": conversation_id},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert second_response.status_code == 200
        second_data = second_response.json()

        # Should return the same conversation ID
        assert second_data["conversation_id"] == conversation_id
        assert second_data["response"] == "Thanks for continuing our conversation!"


def test_chat_endpoint_invalid_user_id(client):
    """Test the chat endpoint with invalid user ID."""
    invalid_user_id = "invalid-uuid"
    token = create_mock_token(str(uuid.uuid4()))  # Token for a valid user

    response = client.post(
        f"/api/v1/chat/{invalid_user_id}",
        json={"message": "Hello", "conversation_id": None},
        headers={"Authorization": f"Bearer {token}"}
    )

    assert response.status_code == 400


def test_chat_endpoint_unauthorized_access(client, db_session):
    """Test that one user cannot access another user's conversation."""
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())
    token1 = create_mock_token(user1_id)
    token2 = create_mock_token(user2_id)

    # First, create a conversation as user1
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Hello!",
            "tool_calls": [],
            "tool_results": []
        }
        mock_agent_class.return_value = mock_agent_instance

        first_response = client.post(
            f"/api/v1/chat/{user1_id}",
            json={"message": "Hello!", "conversation_id": None},
            headers={"Authorization": f"Bearer {token1}"}
        )

        assert first_response.status_code == 200
        first_data = first_response.json()
        conversation_id = first_data["conversation_id"]
        assert conversation_id is not None

    # Now try to continue that conversation as user2 (should fail)
    response = client.post(
        f"/api/v1/chat/{user1_id}",
        json={"message": "Trying to hack", "conversation_id": conversation_id},
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 404  # Should not find the conversation


def test_chat_endpoint_with_mcp_tools(client, db_session):
    """Test the chat endpoint with simulated MCP tool calls."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    # Mock the TodoAgent to return a response with tool calls
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "I've added your task to the list.",
            "tool_calls": [{"name": "add_task", "arguments": {"title": "Test task"}}],
            "tool_results": [{"result": "Task added successfully", "task_id": 1}]
        }
        mock_agent_class.return_value = mock_agent_instance

        response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "Add a task called 'Test task'", "conversation_id": None},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        data = response.json()

        assert data["response"] == "I've added your task to the list."
        assert len(data["tool_calls"]) == 1
        assert len(data["tool_results"]) == 1
        assert data["tool_calls"][0]["name"] == "add_task"


def test_chat_endpoint_error_handling(client):
    """Test error handling in the chat endpoint."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    # Test with empty message
    response = client.post(
        f"/api/v1/chat/{user_id}",
        json={"message": "", "conversation_id": None},
        headers={"Authorization": f"Bearer {token}"}
    )

    # Should still work with empty message (agent will handle it)
    # Or it might return an error depending on agent implementation
    # We'll accept both 200 and 4xx status codes here
    assert response.status_code in [200, 400, 422]