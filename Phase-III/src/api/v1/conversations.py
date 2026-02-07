from fastapi import APIRouter, Depends, HTTPException
from typing import List
from sqlmodel import Session
from uuid import UUID

from ...database import get_session_direct
from ...services.conversation_service import (
    get_conversations_by_user,
    get_conversation_by_id,
    get_conversations_by_user_count
)
from ...services.chat_service import ChatService
from ...models.conversation import ConversationRead

router = APIRouter(prefix="/conversations", tags=["conversations"])


@router.get("/{user_id}", response_model=dict)
async def get_user_conversations(
    user_id: str,
    offset: int = 0,
    limit: int = 20,
    session: Session = Depends(get_session_direct)
):
    """
    Get all conversations for a specific user with pagination.
    """
    try:
        user_uuid = UUID(user_id)
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Invalid user ID format: {user_id}")

    conversations = get_conversations_by_user(session, user_uuid, offset=offset, limit=limit)
    total_count = get_conversations_by_user_count(session, user_uuid)

    # Convert to readable format
    conversation_list = []
    for conv in conversations:
        conversation_data = {
            "id": conv.id,
            "title": conv.title,
            "created_at": conv.created_at.isoformat(),
            "updated_at": conv.updated_at.isoformat()
        }
        conversation_list.append(conversation_data)

    return {
        "conversations": conversation_list,
        "total_count": total_count,
        "offset": offset,
        "limit": limit
    }


@router.get("/{user_id}/{conversation_id}", response_model=dict)
async def get_conversation_detail(
    user_id: str,
    conversation_id: int,
    message_limit: int = 50,
    session: Session = Depends(get_session_direct)
):
    """
    Get details of a specific conversation including its messages.
    """
    try:
        user_uuid = UUID(user_id)
    except ValueError:
        raise HTTPException(status_code=400, detail=f"Invalid user ID format: {user_id}")

    chat_service = ChatService(session)

    try:
        context = await chat_service.get_conversation_context(
            conversation_id=conversation_id,
            user_id=user_id,
            message_limit=message_limit
        )
        return context
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))