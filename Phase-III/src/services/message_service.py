from typing import List, Optional
from sqlmodel import Session, select
from ..models.message import Message, MessageCreate
from datetime import datetime
import uuid


def create_message(session: Session, message_data: MessageCreate) -> Message:
    """
    Create a new message.
    """
    message = Message(
        user_id=message_data.user_id,
        conversation_id=message_data.conversation_id,
        role=message_data.role,
        content=message_data.content,
        tool_calls=message_data.tool_calls,
        tool_responses=message_data.tool_responses
    )
    session.add(message)
    session.commit()
    session.refresh(message)
    return message


def get_message_by_id(session: Session, message_id: int, user_id: uuid.UUID) -> Optional[Message]:
    """
    Get a message by ID for a specific user.
    """
    statement = select(Message).where(
        Message.id == message_id,
        Message.user_id == user_id
    )
    return session.exec(statement).first()


def get_messages_by_conversation(session: Session, conversation_id: int, user_id: uuid.UUID, offset: int = 0, limit: int = 50) -> List[Message]:
    """
    Get messages for a specific conversation and user with pagination.
    """
    statement = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.timestamp).offset(offset).limit(limit)
    results = session.exec(statement).all()
    return results


def get_messages_by_conversation_count(session: Session, conversation_id: int, user_id: uuid.UUID) -> int:
    """
    Get the total count of messages for a specific conversation and user.
    """
    from sqlmodel import func
    statement = select(func.count(Message.id)).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    )
    count = session.exec(statement).one()
    return count


def get_recent_messages(session: Session, conversation_id: int, user_id: uuid.UUID, limit: int = 10) -> List[Message]:
    """
    Get recent messages for a specific conversation and user.
    """
    statement = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.timestamp.desc()).limit(limit)
    results = session.exec(statement).all()
    # Reverse the list to return in chronological order
    return list(reversed(results))


def get_messages_by_conversation_since(session: Session, conversation_id: int, user_id: uuid.UUID, since_datetime: datetime) -> List[Message]:
    """
    Get messages for a specific conversation and user since a certain datetime.
    """
    statement = select(Message).where(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id,
        Message.timestamp >= since_datetime
    ).order_by(Message.timestamp)
    results = session.exec(statement).all()
    return results


def update_message_content(session: Session, message_id: int, user_id: uuid.UUID, content: str) -> Optional[Message]:
    """
    Update a message's content for a specific user.
    """
    message = get_message_by_id(session, message_id, user_id)
    if message:
        message.content = content
        message.timestamp = datetime.utcnow()  # Update timestamp
        session.add(message)
        session.commit()
        session.refresh(message)
    return message


def delete_message(session: Session, message_id: int, user_id: uuid.UUID) -> bool:
    """
    Delete a message for a specific user.
    """
    message = get_message_by_id(session, message_id, user_id)
    if message:
        session.delete(message)
        session.commit()
        return True
    return False