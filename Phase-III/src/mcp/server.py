"""
MCP (Model Context Protocol) server for the AI Todo Chatbot
"""
import asyncio
from typing import Dict, Any, Callable
from pydantic import BaseModel
import json


class MCPServer:
    """
    MCP Server to handle tool registrations and invocations.
    """
    def __init__(self):
        self.tools: Dict[str, Callable] = {}

    def register_tool(self, name: str, func: Callable, description: str, parameters: Dict[str, Any]):
        """
        Register an MCP tool with its schema.
        """
        self.tools[name] = {
            "function": func,
            "description": description,
            "parameters": parameters
        }

    async def call_tool(self, name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """
        Call an MCP tool by name with the provided arguments.
        """
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found")

        tool_info = self.tools[name]
        try:
            # Call the function with provided arguments
            result = await asyncio.to_thread(tool_info["function"], **arguments)
            return {
                "result": result,
                "success": True
            }
        except Exception as e:
            return {
                "error": str(e),
                "success": False
            }

    def get_tool_spec(self, name: str) -> Dict[str, Any]:
        """
        Get the specification for a registered tool.
        """
        if name not in self.tools:
            raise ValueError(f"Tool '{name}' not found")
        return self.tools[name]

    def get_all_tool_specs(self) -> Dict[str, Dict[str, Any]]:
        """
        Get specifications for all registered tools.
        """
        return {name: info for name, info in self.tools.items()}


# Global MCP server instance
mcp_server = MCPServer()


def get_mcp_server():
    """
    Get the global MCP server instance.
    """
    return mcp_server