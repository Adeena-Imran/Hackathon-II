import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, select
from unittest.mock import AsyncMock, patch
import uuid
from uuid import UUID

from src.main import app
from src.database import engine
from src.models.conversation import Conversation
from src.models.message import Message
from src.services.conversation_service import create_conversation_with_title
from src.api.middleware import create_mock_token


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


@pytest.fixture
def db_session():
    with Session(engine) as session:
        yield session


def test_get_user_conversations(client, db_session):
    """Test getting all conversations for a user."""
    # Create a user UUID
    user_id = str(uuid.uuid4())

    # Create some test conversations for the user
    conversation1 = create_conversation_with_title(db_session, UUID(user_id), "First conversation")
    conversation2 = create_conversation_with_title(db_session, UUID(user_id), "Second conversation")

    # Create a mock token for the user
    token = create_mock_token(user_id)

    # Make request to get user conversations
    response = client.get(f"/api/v1/conversations/{user_id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    data = response.json()

    assert "conversations" in data
    assert "total_count" in data
    assert data["total_count"] >= 2

    # Check that our conversations are in the response
    conversation_ids = [conv["id"] for conv in data["conversations"]]
    assert conversation1.id in conversation_ids
    assert conversation2.id in conversation_ids


def test_get_user_conversations_invalid_user_id(client):
    """Test getting conversations with invalid user ID."""
    invalid_user_id = "invalid-uuid"

    # Create a mock token for a valid user to simulate authentication
    valid_user_id = str(uuid.uuid4())
    token = create_mock_token(valid_user_id)

    response = client.get(f"/api/v1/conversations/{invalid_user_id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 400  # Invalid UUID format


def test_get_conversation_detail(client, db_session):
    """Test getting details of a specific conversation."""
    # Create a user UUID
    user_id = str(uuid.uuid4())

    # Create a test conversation
    conversation = create_conversation_with_title(db_session, UUID(user_id), "Test conversation")

    # Create a mock token for the user
    token = create_mock_token(user_id)

    # Make request to get conversation details
    response = client.get(f"/api/v1/conversations/{user_id}/{conversation.id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 200
    data = response.json()

    assert data["conversation_id"] == conversation.id
    assert data["title"] == conversation.title
    assert "messages" in data
    assert "message_count" in data


def test_get_conversation_detail_unauthorized(client, db_session):
    """Test getting conversation details for a conversation that doesn't belong to the user."""
    # Create two different users
    user1_id = str(uuid.uuid4())
    user2_id = str(uuid.uuid4())

    # Create a conversation for user1
    conversation = create_conversation_with_title(db_session, UUID(user1_id), "User1's conversation")

    # Create a mock token for user2
    token = create_mock_token(user2_id)

    # Try to access user1's conversation as user2
    response = client.get(f"/api/v1/conversations/{user1_id}/{conversation.id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 404  # Conversation not found or unauthorized


def test_get_conversation_detail_not_found(client):
    """Test getting details of a non-existent conversation."""
    user_id = str(uuid.uuid4())
    token = create_mock_token(user_id)
    fake_conversation_id = 999999  # Non-existent ID

    response = client.get(f"/api/v1/conversations/{user_id}/{fake_conversation_id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 404


def test_get_conversation_detail_invalid_user_id(client):
    """Test getting conversation details with invalid user ID."""
    invalid_user_id = "invalid-uuid"
    conversation_id = 1  # Doesn't matter since user ID is invalid

    valid_user_id = str(uuid.uuid4())
    token = create_mock_token(valid_user_id)

    response = client.get(f"/api/v1/conversations/{invalid_user_id}/{conversation_id}",
                         headers={"Authorization": f"Bearer {token}"})

    assert response.status_code == 400  # Invalid UUID format