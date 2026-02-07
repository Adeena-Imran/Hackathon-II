import pytest
from unittest.mock import Mock, MagicMock
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool
from uuid import uuid4

from src.models.conversation import Conversation
from src.services.conversation_service import (
    create_conversation, get_conversation_by_id,
    get_conversations_by_user, update_conversation,
    delete_conversation
)
from src.models.conversation import ConversationCreate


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


def test_create_conversation(session):
    """Test creating a new conversation."""
    # Create a mock user ID
    user_id = uuid4()

    # Create conversation data
    conversation_data = ConversationCreate(
        user_id=user_id,
        title="Test Conversation"
    )

    # Create the conversation
    conversation = create_conversation(session, conversation_data)

    # Assertions
    assert conversation.id is not None
    assert conversation.user_id == user_id
    assert conversation.title == "Test Conversation"


def test_get_conversation_by_id(session):
    """Test retrieving a conversation by ID."""
    # Create a mock user ID
    user_id = uuid4()

    # Create a conversation first
    conversation_data = ConversationCreate(
        user_id=user_id,
        title="Test Conversation"
    )
    created_conversation = create_conversation(session, conversation_data)
    conversation_id = created_conversation.id

    # Retrieve the conversation
    retrieved_conversation = get_conversation_by_id(session, conversation_id, user_id)

    # Assertions
    assert retrieved_conversation is not None
    assert retrieved_conversation.id == conversation_id
    assert retrieved_conversation.user_id == user_id
    assert retrieved_conversation.title == "Test Conversation"


def test_get_conversations_by_user(session):
    """Test retrieving all conversations for a user."""
    # Create a mock user ID
    user_id = uuid4()

    # Create multiple conversations for the user
    for i in range(3):
        conversation_data = ConversationCreate(
            user_id=user_id,
            title=f"Test Conversation {i+1}"
        )
        create_conversation(session, conversation_data)

    # Create a conversation for a different user
    other_user_id = uuid4()
    other_conversation_data = ConversationCreate(
        user_id=other_user_id,
        title="Other User Conversation"
    )
    create_conversation(session, other_conversation_data)

    # Retrieve conversations for the first user
    user_conversations = get_conversations_by_user(session, user_id)

    # Assertions
    assert len(user_conversations) == 3
    for conv in user_conversations:
        assert conv.user_id == user_id


def test_update_conversation(session):
    """Test updating a conversation's title."""
    # Create a mock user ID
    user_id = uuid4()

    # Create a conversation first
    conversation_data = ConversationCreate(
        user_id=user_id,
        title="Old Title"
    )
    created_conversation = create_conversation(session, conversation_data)
    conversation_id = created_conversation.id

    # Update the conversation
    new_title = "Updated Title"
    updated_conversation = update_conversation(
        session, conversation_id, user_id, title=new_title
    )

    # Assertions
    assert updated_conversation is not None
    assert updated_conversation.id == conversation_id
    assert updated_conversation.title == new_title


def test_delete_conversation(session):
    """Test deleting a conversation."""
    # Create a mock user ID
    user_id = uuid4()

    # Create a conversation first
    conversation_data = ConversationCreate(
        user_id=user_id,
        title="Test Conversation"
    )
    created_conversation = create_conversation(session, conversation_data)
    conversation_id = created_conversation.id

    # Verify it exists before deletion
    existing_conversation = get_conversation_by_id(session, conversation_id, user_id)
    assert existing_conversation is not None

    # Delete the conversation
    result = delete_conversation(session, conversation_id, user_id)

    # Assertions
    assert result is True

    # Verify it no longer exists
    deleted_conversation = get_conversation_by_id(session, conversation_id, user_id)
    assert deleted_conversation is None


def test_get_nonexistent_conversation(session):
    """Test retrieving a non-existent conversation."""
    user_id = uuid4()
    nonexistent_id = 9999

    # Attempt to retrieve a non-existent conversation
    retrieved_conversation = get_conversation_by_id(session, nonexistent_id, user_id)

    # Assertions
    assert retrieved_conversation is None


def test_update_nonexistent_conversation(session):
    """Test updating a non-existent conversation."""
    user_id = uuid4()
    nonexistent_id = 9999

    # Attempt to update a non-existent conversation
    result = update_conversation(
        session, nonexistent_id, user_id, title="New Title"
    )

    # Assertions
    assert result is None


def test_delete_nonexistent_conversation(session):
    """Test deleting a non-existent conversation."""
    user_id = uuid4()
    nonexistent_id = 9999

    # Attempt to delete a non-existent conversation
    result = delete_conversation(session, nonexistent_id, user_id)

    # Assertions
    assert result is False