from fastapi import APIRouter, Depends, HTTPException, status, Request
from sqlmodel import Session
from typing import Dict, Any, List, Optional
import uuid
import html
import re

from ...database import get_session_direct
from ...api.middleware import verify_jwt
from ...agents.todo_agent import TodoAgent
from ...services.conversation_service import (
    get_conversation_by_id, create_conversation, update_conversation
)
from ...services.message_service import (
    get_messages_by_conversation, create_message
)
from ...models.message import MessageCreate
from ...utils.rate_limiter import rate_limit_check

router = APIRouter()


from pydantic import BaseModel

class ChatRequest(BaseModel):
    message: str
    conversation_id: Optional[int] = None

@router.post("/{user_id}", dependencies=[Depends(verify_jwt)])
async def chat_endpoint(
    request: Request,
    user_id: str,
    chat_request: ChatRequest
):
    """
    Chat endpoint for AI interactions.
    Accepts a message from the user and returns the AI's response.
    """
    message = chat_request.message
    conversation_id = chat_request.conversation_id
    # Validate user_id format
    try:
        user_uuid = uuid.UUID(user_id)
    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    # Get the authenticated user ID from request state
    authenticated_user_id = getattr(request.state, 'user_id', None)
    if authenticated_user_id != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorized to access this user's chat"
        )

    # Check rate limit
    if not rate_limit_check(user_id):
        raise HTTPException(
            status_code=status.HTTP_429_TOO_MANY_REQUESTS,
            detail="Rate limit exceeded. Please slow down your requests."
        )

    # Sanitize input message
    sanitized_message = sanitize_input(message)

    # Create database session
    session = next(get_session_direct())

    try:
        # Create or retrieve conversation
        if conversation_id:
            # Verify that the conversation belongs to the user
            conversation = get_conversation_by_id(session, conversation_id, user_uuid)
            if not conversation:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="Conversation not found or unauthorized"
                )
        else:
            # Create a new conversation
            from ...models.conversation import ConversationCreate
            conversation_data = ConversationCreate(user_id=user_uuid, title=sanitized_message[:50] + "..." if len(sanitized_message) > 50 else sanitized_message)
            conversation = create_conversation(session, conversation_data)
            conversation_id = conversation.id

        # Create the user's message in the database
        user_message_data = MessageCreate(
            conversation_id=conversation_id,
            role="user",
            content=sanitized_message,
            user_id=user_uuid
        )
        user_message = create_message(session, user_message_data)

        # Get conversation history for context
        conversation_messages = get_messages_by_conversation(session, conversation_id, user_uuid)

        # Prepare history for the agent (excluding the current message which was just added)
        history = []
        for msg in conversation_messages[:-1]:  # Exclude the current user message
            history.append({
                "role": msg.role,
                "content": msg.content
            })

        # Process the message with the AI agent
        agent = TodoAgent()
        result = await agent.process_message(
            message=sanitized_message,
            user_id=user_id,
            conversation_history=history
        )

        # Create the assistant's response message in the database
        assistant_message_data = MessageCreate(
            conversation_id=conversation_id,
            role="assistant",
            content=result.get("response", ""),
            user_id=user_uuid,
            tool_calls=result.get("tool_calls"),
            tool_responses=result.get("tool_results")
        )
        assistant_message = create_message(session, assistant_message_data)

        # Update the conversation's updated_at timestamp
        updated_conversation = update_conversation(session, conversation_id, user_uuid)

        # Return the response
        return {
            "conversation_id": conversation_id,
            "response": result.get("response", ""),
            "tool_calls": result.get("tool_calls", []),
            "tool_results": result.get("tool_results", []),
            "message_id": assistant_message.id
        }

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing chat request: {str(e)}"
        )
    finally:
        session.close()


def sanitize_input(text: str) -> str:
    """
    Sanitize user input to prevent injection attacks.
    """
    if not text:
        return text

    # Remove potentially dangerous characters/sequences
    # This is a basic sanitization - in production, consider using a dedicated library
    sanitized = html.escape(text)

    # Remove potential script tags (case-insensitive)
    sanitized = re.sub(r'<script[^>]*>.*?</script>', '', sanitized, flags=re.IGNORECASE)

    # Remove potential javascript: urls
    sanitized = re.sub(r'javascript:', '', sanitized, flags=re.IGNORECASE)

    # Remove potential data: urls that could contain scripts
    sanitized = re.sub(r'data:text/html', '', sanitized, flags=re.IGNORECASE)

    return sanitized.strip()