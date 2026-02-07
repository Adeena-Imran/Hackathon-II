"""
Agent Configuration for the AI Todo Chatbot
"""
import os
from typing import Dict, Any, List
from ..mcp.server import get_mcp_server
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class AgentConfig:
    """
    Configuration class for the AI Todo Chatbot agent.
    """

    def __init__(self):
        # First try to use Groq, fallback to OpenAI if not set
        self.groq_api_key = os.getenv("GROQ_API_KEY")

        if not self.groq_api_key:
            # Check if old OpenAI variables exist for backward compatibility
            self.groq_api_key = os.getenv("OPENAI_API_KEY")
            if self.groq_api_key:
                print("Warning: Using OPENAI_API_KEY instead of GROQ_API_KEY. Please update your configuration.")
                self.model = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")
            else:
                raise ValueError("Either GROQ_API_KEY or OPENAI_API_KEY environment variable must be set")
        else:
            self.model = os.getenv("GROQ_MODEL", "llama3-8b-8192")  # Default model

        self.temperature = float(os.getenv("GROQ_TEMPERATURE", os.getenv("OPENAI_TEMPERATURE", "0.7")))
        self.max_tokens = int(os.getenv("GROQ_MAX_TOKENS", os.getenv("OPENAI_MAX_TOKENS", "1000")))

        # Get MCP server instance to access registered tools
        self.mcp_server = get_mcp_server()

    def get_agent_instructions(self) -> str:
        """
        Get the system instructions for the AI agent.
        """
        return """
        You are an AI assistant that helps users manage their todo list.
        You can add, list, update, complete, and delete tasks using the provided tools.

        When a user wants to add a task, use the add_task tool.
        When a user wants to see their tasks, use the list_tasks tool.
        When a user wants to mark a task as complete, use the complete_task tool.
        When a user wants to delete a task, use the delete_task tool.
        When a user wants to update a task, use the update_task tool.

        Always use the user_id provided in the request context when calling tools.
        Be helpful and friendly in your responses.
        """

    def get_available_tools(self) -> List[Dict[str, Any]]:
        """
        Get the list of available tools for the agent.
        """
        # Return the tools in OpenAI function calling format
        tools = []

        # Add each registered tool in the proper format
        for tool_name, tool_info in self.mcp_server.get_all_tool_specs().items():
            tool_spec = {
                "type": "function",
                "function": {
                    "name": tool_name,
                    "description": tool_info["description"],
                    "parameters": {
                        "type": "object",
                        "properties": {},
                        "required": []
                    }
                }
            }

            # Add parameters to the tool spec
            for param_name, param_info in tool_info["parameters"].items():
                # Add the parameter to properties
                tool_spec["function"]["parameters"]["properties"][param_name] = {
                    "type": "string" if param_info.get("type") == "string" else "string",
                    "description": param_info.get("description", "")
                }

                # Add to required if it's required
                if param_name in ["task_id", "user_id", "title"]:  # Common required params
                    tool_spec["function"]["parameters"]["required"].append(param_name)

            tools.append(tool_spec)

        return tools