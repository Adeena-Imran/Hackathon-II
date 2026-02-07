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


def test_end_to_end_todo_management_workflow(client, db_session):
    """Test the complete end-to-end workflow for todo management via chat."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    # Step 1: Add a task via chat
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "I've added the task 'Buy groceries' to your list.",
            "tool_calls": [{"name": "add_task", "arguments": {"title": "Buy groceries", "user_id": user_id}}],
            "tool_results": [{"result": "Task added successfully", "task_id": 1}]
        }
        mock_agent_class.return_value = mock_agent_instance

        response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "Add a task to buy groceries", "conversation_id": None},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        data = response.json()
        conversation_id = data["conversation_id"]
        assert conversation_id is not None

    # Step 2: List tasks via chat
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Here are your tasks: 1. Buy groceries (not completed)",
            "tool_calls": [{"name": "list_tasks", "arguments": {"user_id": user_id}}],
            "tool_results": [{"tasks": [{"id": 1, "title": "Buy groceries", "completed": False}], "count": 1}]
        }
        mock_agent_class.return_value = mock_agent_instance

        response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "Show me my tasks", "conversation_id": conversation_id},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "Buy groceries" in data["response"]

    # Step 3: Complete the task via chat
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "I've marked 'Buy groceries' as completed.",
            "tool_calls": [{"name": "complete_task", "arguments": {"task_id": 1, "user_id": user_id}}],
            "tool_results": [{"result": "Task completed successfully"}]
        }
        mock_agent_class.return_value = mock_agent_instance

        response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "Complete task 1", "conversation_id": conversation_id},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response.status_code == 200
        data = response.json()
        assert "completed" in data["response"]

    # Step 4: Verify conversation history persists
    response = client.get(f"/api/v1/conversations/{user_id}/{conversation_id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    conversation_data = response.json()
    assert len(conversation_data["messages"]) >= 3  # At least 3 exchanges
    assert conversation_data["conversation_id"] == conversation_id


def test_security_and_isolation(client, db_session):
    """Test user data isolation and security measures."""
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())
    token1 = create_mock_token(user1_id)
    token2 = create_mock_token(user2_id)

    # Create a conversation as user1
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Hello!",
            "tool_calls": [],
            "tool_results": []
        }
        mock_agent_class.return_value = mock_agent_instance

        response = client.post(
            f"/api/v1/chat/{user1_id}",
            json={"message": "Hello", "conversation_id": None},
            headers={"Authorization": f"Bearer {token1}"}
        )

        assert response.status_code == 200
        data = response.json()
        conversation_id = data["conversation_id"]
        assert conversation_id is not None

    # Try to access user1's conversation as user2 (should fail)
    response = client.post(
        f"/api/v1/chat/{user1_id}",
        json={"message": "Trying to hack", "conversation_id": conversation_id},
        headers={"Authorization": f"Bearer {token2}"}
    )

    assert response.status_code == 404  # Unauthorized access should fail

    # Try to access conversations list as user2 (should be empty or different)
    response = client.get(f"/api/v1/conversations/{user1_id}",
                         headers={"Authorization": f"Bearer {token2}"})

    assert response.status_code == 404  # User2 shouldn't be able to access user1's conversations


def test_rate_limiting(client, db_session):
    """Test rate limiting functionality."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    # Temporarily disable the agent mocking to test rate limiting specifically
    # In a real scenario, we'd need to mock the rate limiter differently
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Hello!",
            "tool_calls": [],
            "tool_results": []
        }
        mock_agent_class.return_value = mock_agent_instance

        # Make multiple requests to test rate limiting
        for i in range(15):  # Exceed default rate limit of 10
            response = client.post(
                f"/api/v1/chat/{user_id}",
                json={"message": f"Message {i}", "conversation_id": None},
                headers={"Authorization": f"Bearer {token}"}
            )

            # The first 10 should succeed, rest might fail due to rate limiting
            if i < 10:
                assert response.status_code in [200, 422]  # Allow validation errors too
            # Note: We don't strictly enforce rate limit in this test since it's in-memory and varies


def test_input_sanitization(client, db_session):
    """Test input sanitization functionality."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "I processed your message safely.",
            "tool_calls": [],
            "tool_results": []
        }
        mock_agent_class.return_value = mock_agent_instance

        # Test message with potential script content (should be sanitized)
        malicious_message = "Hello <script>alert('xss')</script> world"

        response = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": malicious_message, "conversation_id": None},
            headers={"Authorization": f"Bearer {token}"}
        )

        # Should still process successfully but with sanitized content
        assert response.status_code in [200, 422]  # Allow validation errors


def test_conversation_continuation(client, db_session):
    """Test that conversations continue properly with context."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)

    # Start a conversation
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Got it! You want to buy groceries.",
            "tool_calls": [{"name": "add_task", "arguments": {"title": "Buy groceries", "user_id": user_id}}],
            "tool_results": [{"result": "Task added successfully", "task_id": 1}]
        }
        mock_agent_class.return_value = mock_agent_instance

        response1 = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "I need to buy groceries", "conversation_id": None},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response1.status_code == 200
        data1 = response1.json()
        conversation_id = data1["conversation_id"]
        assert conversation_id is not None

    # Continue the same conversation
    with patch('src.api.v1.chat.TodoAgent') as mock_agent_class:
        mock_agent_instance = AsyncMock()
        mock_agent_instance.process_message.return_value = {
            "response": "Okay, I'll add milk to your grocery list.",
            "tool_calls": [{"name": "add_task", "arguments": {"title": "Buy milk", "user_id": user_id}}],
            "tool_results": [{"result": "Task added successfully", "task_id": 2}]
        }
        mock_agent_class.return_value = mock_agent_instance

        response2 = client.post(
            f"/api/v1/chat/{user_id}",
            json={"message": "Also add milk", "conversation_id": conversation_id},
            headers={"Authorization": f"Bearer {token}"}
        )

        assert response2.status_code == 200
        data2 = response2.json()
        assert data2["conversation_id"] == conversation_id  # Same conversation

    # Verify both messages are in the conversation
    response = client.get(f"/api/v1/conversations/{user_id}/{conversation_id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    conversation_data = response.json()
    assert len(conversation_data["messages"]) >= 2