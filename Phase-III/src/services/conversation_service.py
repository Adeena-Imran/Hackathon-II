from typing import List, Optional
from sqlmodel import Session, select
from ..models.conversation import Conversation, ConversationCreate, generate_conversation_title
from datetime import datetime
import uuid


def create_conversation(session: Session, conversation_data: ConversationCreate) -> Conversation:
    """
    Create a new conversation.
    """
    conversation = Conversation(
        user_id=conversation_data.user_id,
        title=conversation_data.title
    )
    session.add(conversation)
    session.commit()
    session.refresh(conversation)
    return conversation


def create_conversation_with_title(session: Session, user_id: uuid.UUID, first_message: str) -> Conversation:
    """
    Create a new conversation with an auto-generated title based on the first message.
    """
    title = generate_conversation_title(first_message)
    conversation_data = ConversationCreate(
        user_id=user_id,
        title=title
    )
    return create_conversation(session, conversation_data)


def get_conversation_by_id(session: Session, conversation_id: int, user_id: uuid.UUID) -> Optional[Conversation]:
    """
    Get a conversation by ID for a specific user.
    """
    statement = select(Conversation).where(
        Conversation.id == conversation_id,
        Conversation.user_id == user_id
    )
    return session.exec(statement).first()


def get_conversations_by_user(session: Session, user_id: uuid.UUID, offset: int = 0, limit: int = 20) -> List[Conversation]:
    """
    Get conversations for a specific user with pagination.
    """
    statement = select(Conversation).where(
        Conversation.user_id == user_id
    ).order_by(Conversation.updated_at.desc()).offset(offset).limit(limit)
    results = session.exec(statement).all()
    return results


def get_conversations_by_user_count(session: Session, user_id: uuid.UUID) -> int:
    """
    Get the total count of conversations for a specific user.
    """
    from sqlmodel import func
    statement = select(func.count(Conversation.id)).where(Conversation.user_id == user_id)
    count = session.exec(statement).one()
    return count


def update_conversation(session: Session, conversation_id: int, user_id: uuid.UUID, title: Optional[str] = None) -> Optional[Conversation]:
    """
    Update a conversation's title for a specific user.
    """
    conversation = get_conversation_by_id(session, conversation_id, user_id)
    if conversation and title is not None:
        conversation.title = title
        conversation.updated_at = datetime.utcnow()
        session.add(conversation)
        session.commit()
        session.refresh(conversation)
    return conversation


def update_conversation_timestamp(session: Session, conversation_id: int, user_id: uuid.UUID) -> Optional[Conversation]:
    """
    Update a conversation's timestamp without changing other fields.
    """
    conversation = get_conversation_by_id(session, conversation_id, user_id)
    if conversation:
        conversation.updated_at = datetime.utcnow()
        session.add(conversation)
        session.commit()
        session.refresh(conversation)
    return conversation


def delete_conversation(session: Session, conversation_id: int, user_id: uuid.UUID) -> bool:
    """
    Delete a conversation for a specific user.
    """
    conversation = get_conversation_by_id(session, conversation_id, user_id)
    if conversation:
        session.delete(conversation)
        session.commit()
        return True
    return False