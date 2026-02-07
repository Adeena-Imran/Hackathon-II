"""
AI Todo Agent for the AI Todo Chatbot
"""
from groq import Groq
from typing import Dict, Any, List, Optional
from .agent_config import AgentConfig
from ..mcp.server import get_mcp_server


class TodoAgent:
    """
    AI Agent that handles todo list management using natural language.
    """

    def __init__(self):
        self.config = AgentConfig()
        self.client = Groq(api_key=self.config.groq_api_key)
        self.mcp_server = get_mcp_server()

    async def process_message(self, message: str, user_id: str, conversation_history: List[Dict[str, str]] = None) -> Dict[str, Any]:
        """
        Process a user message and return the agent's response.

        Args:
            message: The user's message
            user_id: The UUID of the user
            conversation_history: Previous conversation messages

        Returns:
            Dictionary with response and any tool calls made
        """
        # Validate input
        if not message or not message.strip():
            return {
                "response": "I didn't receive a message. Could you please repeat that?",
                "tool_calls": [],
                "tool_results": []
            }

        # Build the conversation context
        messages = [
            {
                "role": "system",
                "content": self.config.get_agent_instructions() + "\n\nRespond in JSON format with 'action' and 'response' fields. Action should be one of: 'add_task', 'list_tasks', 'complete_task', 'update_task', 'delete_task', 'none'. Include arguments in a separate 'arguments' field."
            }
        ]

        # Add conversation history if provided, with token limit management
        if conversation_history:
            # Limit conversation history to prevent token limits
            # Start from the most recent messages and work backward
            limited_history = self._limit_conversation_history(conversation_history)

            for msg in limited_history:
                messages.append({
                    "role": msg.get("role", "user"),
                    "content": msg.get("content", "")
                })

        # Add the current user message
        messages.append({
            "role": "user",
            "content": f"User message: {message}\n\nRespond in valid JSON format with the following structure: {{'action': '...', 'arguments': {{}}, 'response': '...'}}. Action should be one of: 'add_task', 'list_tasks', 'complete_task', 'update_task', 'delete_task', 'none'."
        })

        try:
            # Call the Groq API
            response = self.client.chat.completions.create(
                model=self.config.model,
                messages=messages,
                temperature=self.config.temperature,
                max_tokens=self.config.max_tokens,
                response_format={"type": "json_object"}  # Request JSON response
            )

            # Process the response
            response_content = response.choices[0].message.content

            # Parse the JSON response
            import json
            try:
                parsed_response = json.loads(response_content)
                action = parsed_response.get('action', 'none')
                arguments = parsed_response.get('arguments', {})
                ai_response = parsed_response.get('response', '')
            except json.JSONDecodeError:
                # If JSON parsing fails, try to extract action using simple pattern matching
                response_lower = response_content.lower()

                if 'add' in response_lower or 'create' in response_lower:
                    action = 'add_task'
                    # Try to extract task title
                    import re
                    title_match = re.search(r"['\"]([^'\"]*?)['\"]", response_content)
                    if title_match:
                        arguments = {'title': title_match.group(1), 'user_id': user_id}
                    else:
                        arguments = {'title': message.replace('add', '').replace('create', '').strip(), 'user_id': user_id}
                elif 'list' in response_lower or 'show' in response_lower:
                    action = 'list_tasks'
                    arguments = {'user_id': user_id}
                elif 'complete' in response_lower or 'done' in response_lower:
                    action = 'complete_task'
                    # Try to extract task ID
                    import re
                    id_match = re.search(r'\d+', response_content)
                    if id_match:
                        arguments = {'task_id': int(id_match.group()), 'user_id': user_id}
                    else:
                        arguments = {'task_id': 1, 'user_id': user_id}  # default to task 1
                elif 'update' in response_lower or 'change' in response_lower:
                    action = 'update_task'
                    arguments = {'task_id': 1, 'title': message.replace('update', '').replace('change', '').strip(), 'user_id': user_id}
                elif 'delete' in response_lower or 'remove' in response_lower:
                    action = 'delete_task'
                    # Try to extract task ID
                    import re
                    id_match = re.search(r'\d+', response_content)
                    if id_match:
                        arguments = {'task_id': int(id_match.group()), 'user_id': user_id}
                    else:
                        arguments = {'task_id': 1, 'user_id': user_id}  # default to task 1
                else:
                    action = 'none'
                    arguments = {}
                    ai_response = response_content

            result = {
                "response": ai_response or f"I processed your request: {message}",
                "tool_calls": [],
                "tool_results": []
            }

            # If there's an action to perform, execute the corresponding tool
            if action != 'none':
                # Ensure user_id is included in the arguments
                if "user_id" not in arguments:
                    arguments["user_id"] = user_id

                # Execute the tool based on action
                if action in ['add_task', 'list_tasks', 'complete_task', 'update_task', 'delete_task']:
                    try:
                        tool_result = await self.mcp_server.call_tool(action, arguments)

                        result["tool_calls"].append({
                            "name": action,
                            "arguments": arguments
                        })
                        result["tool_results"].append(tool_result)

                        # Update response with tool result if not already set
                        if not ai_response:
                            result["response"] = f"I've processed your request. Result: {str(tool_result)}"
                    except Exception as tool_error:
                        result["response"] = f"I encountered an error executing the action: {str(tool_error)}"
                else:
                    result["response"] = f"I'm not sure how to handle that action: {action}"

            return result

        except Exception as e:
            return {
                "response": f"Sorry, I encountered an error processing your request: {str(e)}",
                "tool_calls": [],
                "tool_results": [],
                "error": str(e)
            }

    async def recognize_intent(self, message: str) -> str:
        """
        Recognize the user's intent from their message.
        """
        # This is a simple implementation - in a more advanced system,
        # this could use more sophisticated NLP or be handled by the LLM
        message_lower = message.lower()

        if any(word in message_lower for word in ["add", "create", "new", "make"]):
            return "add_task"
        elif any(word in message_lower for word in ["list", "show", "see", "my"]):
            return "list_tasks"
        elif any(word in message_lower for word in ["complete", "done", "finish", "mark"]):
            return "complete_task"
        elif any(word in message_lower for word in ["delete", "remove", "cancel"]):
            return "delete_task"
        elif any(word in message_lower for word in ["update", "change", "edit", "modify"]):
            return "update_task"
        else:
            return "unknown"

    def _limit_conversation_history(self, history: List[Dict[str, str]], max_messages: int = 20) -> List[Dict[str, str]]:
        """
        Limit conversation history to prevent token limit issues.

        Args:
            history: Full conversation history
            max_messages: Maximum number of messages to include

        Returns:
            Limited conversation history, keeping the most recent messages
        """
        if len(history) <= max_messages:
            return history

        # Keep the most recent messages, but ensure we don't cut off important context
        # Preserve the first message (initial context) and the most recent messages
        if len(history) > max_messages:
            # Keep first 5 and last (max_messages-5) messages
            split_point = max_messages - 5
            if split_point <= 0:
                return history[-max_messages:]

            first_part = history[:5]
            last_part = history[-split_point:]
            return first_part + last_part

        return history[-max_messages:]