"""
Chat Service for orchestrating conversation flow in the AI Todo Chatbot
"""
from typing import Dict, Any, List, Optional
from sqlmodel import Session
from uuid import UUID
import uuid
from datetime import datetime

from ..models.message import Message, MessageCreate
from ..models.conversation import Conversation, generate_conversation_title
from ..services.conversation_service import (
    get_conversation_by_id,
    create_conversation_with_title,
    update_conversation_timestamp
)
from ..services.message_service import (
    get_messages_by_conversation,
    create_message
)
from ..agents.todo_agent import TodoAgent


class ChatService:
    """
    Service class to orchestrate the conversation flow between user and AI agent.
    """

    def __init__(self, session: Session):
        self.session = session
        self.agent = TodoAgent()

    async def process_user_message(
        self,
        user_id: str,
        message_content: str,
        conversation_id: Optional[int] = None
    ) -> Dict[str, Any]:
        """
        Process a user message and return the AI's response.

        Args:
            user_id: The UUID of the user as a string
            message_content: The content of the user's message
            conversation_id: Optional conversation ID (creates new if None)

        Returns:
            Dictionary containing the response and conversation details
        """
        # Convert user_id to UUID
        try:
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid user ID format: {user_id}")

        # Get or create conversation
        if conversation_id:
            conversation = get_conversation_by_id(self.session, conversation_id, user_uuid)
            if not conversation:
                raise ValueError(f"Conversation {conversation_id} not found or unauthorized")
        else:
            # Create a new conversation with an auto-generated title
            conversation = create_conversation_with_title(self.session, user_uuid, message_content)
            conversation_id = conversation.id

        # Create the user's message in the database
        user_message_data = MessageCreate(
            conversation_id=conversation_id,
            role="user",
            content=message_content,
            user_id=user_uuid
        )
        user_message = create_message(self.session, user_message_data)

        # Retrieve conversation history for context
        conversation_messages = get_messages_by_conversation(self.session, conversation_id, user_uuid)

        # Prepare history for the agent (excluding the current message which was just added)
        history = []
        for msg in conversation_messages[:-1]:  # Exclude the current user message
            history.append({
                "role": msg.role,
                "content": msg.content
            })

        # Process the message with the AI agent
        result = await self.agent.process_message(
            message=message_content,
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
        assistant_message = create_message(self.session, assistant_message_data)

        # Update the conversation's timestamp
        updated_conversation = update_conversation_timestamp(self.session, conversation_id, user_uuid)

        # Return the complete response
        return {
            "conversation_id": conversation_id,
            "response": result.get("response", ""),
            "tool_calls": result.get("tool_calls", []),
            "tool_results": result.get("tool_results", []),
            "message_id": assistant_message.id,
            "success": True
        }

    async def get_conversation_context(
        self,
        conversation_id: int,
        user_id: str,
        message_limit: int = 20
    ) -> Dict[str, Any]:
        """
        Get the conversation context for resuming a conversation.

        Args:
            conversation_id: The ID of the conversation
            user_id: The UUID of the user as a string
            message_limit: Maximum number of recent messages to return

        Returns:
            Dictionary containing conversation context
        """
        # Convert user_id to UUID
        try:
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid user ID format: {user_id}")

        # Verify conversation belongs to user
        conversation = get_conversation_by_id(self.session, conversation_id, user_uuid)
        if not conversation:
            raise ValueError(f"Conversation {conversation_id} not found or unauthorized")

        # Get recent messages
        messages = get_messages_by_conversation(self.session, conversation_id, user_uuid, limit=message_limit)

        # Format the context
        context = {
            "conversation_id": conversation_id,
            "title": conversation.title,
            "created_at": conversation.created_at.isoformat() if conversation.created_at else None,
            "updated_at": conversation.updated_at.isoformat() if conversation.updated_at else None,
            "messages": [
                {
                    "id": msg.id,
                    "role": msg.role,
                    "content": msg.content,
                    "timestamp": msg.timestamp.isoformat() if msg.timestamp else None,
                    "has_tool_calls": msg.tool_calls is not None,
                    "has_tool_responses": msg.tool_responses is not None
                }
                for msg in messages
            ],
            "message_count": len(messages)
        }

        return context

    async def serialize_conversation_for_agent(
        self,
        conversation_id: int,
        user_id: str
    ) -> List[Dict[str, str]]:
        """
        Serialize conversation history for the AI agent context.

        Args:
            conversation_id: The ID of the conversation
            user_id: The UUID of the user as a string

        Returns:
            List of message dictionaries for the agent
        """
        # Convert user_id to UUID
        try:
            user_uuid = uuid.UUID(user_id)
        except ValueError:
            raise ValueError(f"Invalid user ID format: {user_id}")

        # Verify conversation belongs to user
        conversation = get_conversation_by_id(self.session, conversation_id, user_uuid)
        if not conversation:
            raise ValueError(f"Conversation {conversation_id} not found or unauthorized")

        # Get all messages in the conversation
        messages = get_messages_by_conversation(self.session, conversation_id, user_uuid)

        # Serialize for agent context
        serialized_messages = [
            {
                "role": msg.role,
                "content": msg.content
            }
            for msg in messages
        ]

        return serialized_messages


def create_chat_service(session: Session) -> ChatService:
    """
    Create an instance of ChatService.
    """
    return ChatService(session)