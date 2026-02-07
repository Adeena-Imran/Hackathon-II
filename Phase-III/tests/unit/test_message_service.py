import pytest
from sqlmodel import SQLModel, Session, create_engine
from sqlmodel.pool import StaticPool
from uuid import uuid4

from src.models.message import MessageCreate
from src.models.conversation import ConversationCreate
from src.services.message_service import (
    create_message, get_message_by_id,
    get_messages_by_conversation, get_recent_messages,
    update_message_content, delete_message
)
from src.services.conversation_service import create_conversation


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


def test_create_message(session):
    """Test creating a new message."""
    # Create a user and conversation first
    user_id = uuid4()
    conversation_data = ConversationCreate(user_id=user_id, title="Test Conversation")
    conversation = create_conversation(session, conversation_data)

    # Create message data
    message_data = MessageCreate(
        user_id=user_id,
        conversation_id=conversation.id,
        role="user",
        content="Hello, world!"
    )

    # Create the message
    message = create_message(session, message_data)

    # Assertions
    assert message.id is not None
    assert message.user_id == user_id
    assert message.conversation_id == conversation.id
    assert message.role == "user"
    assert message.content == "Hello, world!"


def test_get_message_by_id(session):
    """Test retrieving a message by ID."""
    # Create a user and conversation first
    user_id = uuid4()
    conversation_data = ConversationCreate(user_id=user_id, title="Test Conversation")
    conversation = create_conversation(session, conversation_data)

    # Create a message first
    message_data = MessageCreate(
        user_id=user_id,
        conversation_id=conversation.id,
        role="user",
        content="Hello, world!"
    )
    created_message = create_message(session, message_data)
    message_id = created_message.id

    # Retrieve the message
    retrieved_message = get_message_by_id(session, message_id, user_id)

    # Assertions
    assert retrieved_message is not None
    assert retrieved_message.id == message_id
    assert retrieved_message.user_id == user_id
    assert retrieved_message.content == "Hello, world!"


def test_get_messages_by_conversation(session):
    """Test retrieving all messages for a conversation."""
    # Create a user and conversation first
    user_id = uuid4()
    conversation_data = ConversationCreate(user_id=user_id, title="Test Conversation")
    conversation = create_conversation(session, conversation_data)

    # Create multiple messages for the conversation
    for i in range(3):
        message_data = MessageCreate(
            user_id=user_id,
            conversation_id=conversation.id,
            role="user",
            content=f"Message {i+1}"
        )
        create_message(session, message_data)

    # Create a message for a different conversation
    other_conversation_data = ConversationCreate(user_id=user_id, title="Other Conversation")
    other_conversation = create_conversation(session, other_conversation_data)

    other_message_data = MessageCreate(
        user_id=user_id,
        conversation_id=other_conversation.id,
        role="user",
        content="Other message"
    )
    create_message(session, other_message_data)

    # Retrieve messages for the first conversation
    conversation_messages = get_messages_by_conversation(session, conversation.id, user_id)

    # Assertions
    assert len(conversation_messages) == 3
    for msg in conversation_messages:
        assert msg.conversation_id == conversation.id
        assert msg.user_id == user_id


def test_get_recent_messages(session):
    """Test retrieving recent messages for a conversation."""
    # Create a user and conversation first
    user_id = uuid4()
    conversation_data = ConversationCreate(user_id=user_id, title="Test Conversation")
    conversation = create_conversation(session, conversation_data)

    # Create multiple messages for the conversation
    for i in range(5):
        message_data = MessageCreate(
            user_id=user_id,
            conversation_id=conversation.id,
            role="user",
            content=f"Message {i+1}"
        )
        create_message(session, message_data)

    # Retrieve the 3 most recent messages
    recent_messages = get_recent_messages(session, conversation.id, user_id, limit=3)

    # Assertions
    assert len(recent_messages) == 3
    # Check that they are in chronological order (oldest first)
    assert recent_messages[0].content == "Message 3"
    assert recent_messages[1].content == "Message 4"
    assert recent_messages[2].content == "Message 5"


def test_update_message_content(session):
    """Test updating a message's content."""
    # Create a user and conversation first
    user_id = uuid4()
    conversation_data = ConversationCreate(user_id=user_id, title="Test Conversation")
    conversation = create_conversation(session, conversation_data)

    # Create a message first
    message_data = MessageCreate(
        user_id=user_id,
        conversation_id=conversation.id,
        role="user",
        content="Original content"
    )
    created_message = create_message(session, message_data)
    message_id = created_message.id

    # Update the message content
    new_content = "Updated content"
    updated_message = update_message_content(session, message_id, user_id, new_content)

    # Assertions
    assert updated_message is not None
    assert updated_message.id == message_id
    assert updated_message.content == new_content


def test_delete_message(session):
    """Test deleting a message."""
    # Create a user and conversation first
    user_id = uuid4()
    conversation_data = ConversationCreate(user_id=user_id, title="Test Conversation")
    conversation = create_conversation(session, conversation_data)

    # Create a message first
    message_data = MessageCreate(
        user_id=user_id,
        conversation_id=conversation.id,
        role="user",
        content="Message to delete"
    )
    created_message = create_message(session, message_data)
    message_id = created_message.id

    # Verify it exists before deletion
    existing_message = get_message_by_id(session, message_id, user_id)
    assert existing_message is not None

    # Delete the message
    result = delete_message(session, message_id, user_id)

    # Assertions
    assert result is True

    # Verify it no longer exists
    deleted_message = get_message_by_id(session, message_id, user_id)
    assert deleted_message is None


def test_get_nonexistent_message(session):
    """Test retrieving a non-existent message."""
    user_id = uuid4()
    nonexistent_id = 9999

    # Attempt to retrieve a non-existent message
    retrieved_message = get_message_by_id(session, nonexistent_id, user_id)

    # Assertions
    assert retrieved_message is None


def test_update_nonexistent_message(session):
    """Test updating a non-existent message."""
    user_id = uuid4()
    nonexistent_id = 9999

    # Attempt to update a non-existent message
    result = update_message_content(session, nonexistent_id, user_id, "New content")

    # Assertions
    assert result is None


def test_delete_nonexistent_message(session):
    """Test deleting a non-existent message."""
    user_id = uuid4()
    nonexistent_id = 9999

    # Attempt to delete a non-existent message
    result = delete_message(session, nonexistent_id, user_id)

    # Assertions
    assert result is False


def test_cross_user_isolation(session):
    """Test that users cannot access each other's messages."""
    # Create two users
    user1_id = uuid4()
    user2_id = uuid4()

    # Create conversations for each user
    conv1_data = ConversationCreate(user_id=user1_id, title="User 1 Conversation")
    conv1 = create_conversation(session, conv1_data)

    conv2_data = ConversationCreate(user_id=user2_id, title="User 2 Conversation")
    conv2 = create_conversation(session, conv2_data)

    # Create a message for user 1
    msg1_data = MessageCreate(
        user_id=user1_id,
        conversation_id=conv1.id,
        role="user",
        content="User 1 message"
    )
    msg1 = create_message(session, msg1_data)

    # User 2 should not be able to access user 1's message
    user2_msg = get_message_by_id(session, msg1.id, user2_id)
    assert user2_msg is None

    # User 1 should be able to access their own message
    user1_msg = get_message_by_id(session, msg1.id, user1_id)
    assert user1_msg is not None
    assert user1_msg.id == msg1.id