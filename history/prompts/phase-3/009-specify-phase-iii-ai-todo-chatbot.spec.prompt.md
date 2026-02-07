---
id: 9
title: Specify Phase-III AI Todo Chatbot
stage: spec
date: 2026-01-16
model: Claude Sonnet 4.5
surface: agent
feature: ai-todo-chatbot
branch: 001-ai-todo-chatbot
user: PMLS
command: /sp.specify You are to generate a complete, implementation-ready specification for Phase-III of a multi-phase hackathon project: an AI-powered Todo Chatbot.
labels: ["spec", "ai", "chatbot", "todo", "mcp"]
links:
  spec: "specs/001-ai-todo-chatbot/spec.md"
  ticket: null
  adr: null
  pr: null
files:
  - "specs/001-ai-todo-chatbot/spec.md"
  - "specs/001-ai-todo-chatbot/checklists/requirements.md"
tests: []
outcome: Specification successfully created for Phase-III AI Todo Chatbot
evaluation: Complete specification with user scenarios, requirements, and success criteria
---

# Prompt History Record: Specify Phase-III AI Todo Chatbot

## PROMPT_TEXT

You are to generate a complete, implementation-ready specification for Phase-III of a multi-phase hackathon project: an AI-powered Todo Chatbot.

This project follows the Agentic Dev Stack workflow strictly:
Write spec → Generate plan → Break into tasks → Implement using Claude Code.
No manual coding is allowed.

----------------------------------------------------------------
PROJECT CONTEXT
----------------------------------------------------------------
Previous phases are already completed:

• Phase-I: In-memory Python console todo app
• Phase-II: Full-stack web app using Next.js, FastAPI, Neon PostgreSQL, and Better Auth

Phase-III builds directly on Phase-II's backend, database, and authentication system and adds a natural-language AI chatbot interface.

----------------------------------------------------------------
PHASE-III OBJECTIVE
----------------------------------------------------------------
Create an AI-powered chatbot that allows users to manage todos through natural language.

The chatbot must:
- Use AI agents to interpret user intent
- Invoke MCP tools to perform task operations
- Persist all conversation state in the database
- Remain stateless at the server level
- Resume conversations after server restarts

----------------------------------------------------------------
MANDATORY FOLDER & FILE STRUCTURE
----------------------------------------------------------------
Phase-III MUST follow the same folder and file organization used in Phase-I and Phase-II.

Required structure:

/Phase-III
  /src
  /tests (and so on)

/history/prompts/phase-3
  - specify
  - plan
  - tasks
  - implement

Do not introduce a new structural pattern.
Maintain consistency with prior phases so Spec-Kit Plus can operate uniformly.

----------------------------------------------------------------
TECHNOLOGY STACK
----------------------------------------------------------------
Frontend: OpenAI ChatKit
Backend: Python FastAPI
AI Framework: OpenAI Agents SDK
MCP Server: Official MCP SDK
ORM: SQLModel
Database: Neon Serverless PostgreSQL
Authentication: Better Auth (already implemented in Phase-II)

----------------------------------------------------------------
MCP SERVER & CONTEXT7
----------------------------------------------------------------
An MCP server from Context7 is already connected.

When designing:
- MCP tools
- Agent behavior
- Tool schemas

You SHOULD rely on the Official MCP SDK documentation and Context7 documentation to ensure correctness and best practices.

MCP tools must be stateless and persist all state in the database.

----------------------------------------------------------------
DATABASE MODELS
----------------------------------------------------------------
Reuse and extend Phase-II models where applicable:

Task
- user_id
- id
- title
- description
- completed
- created_at
- updated_at

Conversation
- user_id
- id
- created_at
- updated_at

Message
- user_id
- id
- conversation_id
- role (user | assistant)
- content
- created_at

----------------------------------------------------------------
CHAT API
----------------------------------------------------------------
Endpoint:
POST /api/{user_id}/chat

Request:
- conversation_id (integer, optional)
- message (string, required)

Response:
- conversation_id (integer)
- response (string)
- tool_calls (array)

----------------------------------------------------------------
MCP TOOLS (REQUIRED)
----------------------------------------------------------------
The MCP server MUST expose these tools:

add_task
list_tasks
complete_task
delete_task
update_task

Each tool must follow the exact parameters, return values, and behavior described in the Phase-III requirements.

----------------------------------------------------------------
AGENT BEHAVIOR SPECIFICATION
----------------------------------------------------------------
The AI agent must:

- Use add_task when users say add/create/remember
- Use list_tasks for show/list/pending/completed queries
- Use complete_task for done/complete/finished
- Use delete_task for delete/remove/cancel
- Use update_task for change/update/rename
- Confirm every action with a friendly response
- Gracefully handle errors such as missing tasks

----------------------------------------------------------------
STATELESS CONVERSATION FLOW
----------------------------------------------------------------
Each request must:

1. Receive user message
2. Load conversation history from database
3. Append new user message
4. Store message
5. Run AI agent with MCP tools
6. Execute tool calls
7. Store assistant response
8. Return response to client

The server MUST NOT store in-memory state.

----------------------------------------------------------------
ENVIRONMENT VARIABLES
----------------------------------------------------------------
The system relies on the following environment variables:

- NEON_DATABASE_URL
  PostgreSQL connection string for Neon Serverless DB

- BETTER_AUTH_SECRET
  Secret used by Better Auth for authentication

These variables must be referenced in the spec but NEVER hardcoded.
Assume they are provided via a `.env` file in local and production environments.

----------------------------------------------------------------
DELIVERABLES
----------------------------------------------------------------
The spec must define:

- /frontend using OpenAI ChatKit
- /backend using FastAPI + Agents SDK + MCP SDK
- /specs for agent and MCP tool definitions
- Database migration strategy
- README updates with setup and environment instructions

----------------------------------------------------------------
GOAL OF THIS SPEC
----------------------------------------------------------------
Produce a Phase-III specification that is:

- Detailed enough for Spec-Kit Plus to generate a full plan and tasks
- Consistent with earlier phases
- Explicit about MCP usage, stateless design, and AI agent behavior
- Ready for automated implementation via Claude Code

Generate the complete Phase-III specification accordingly.

## RESPONSE_TEXT

Created a complete specification for Phase-III AI Todo Chatbot that includes user scenarios, functional requirements, key entities, and success criteria. The specification defines how users will interact with the AI-powered chatbot to manage their todos using natural language, while maintaining stateless server architecture and persisting all conversation history in the database. The spec integrates with existing MCP tools and maintains consistency with previous phases of the project.
