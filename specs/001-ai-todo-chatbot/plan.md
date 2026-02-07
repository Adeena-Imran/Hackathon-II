# Implementation Plan: Phase-III AI-Powered Todo Chatbot

**Branch**: `001-ai-todo-chatbot` | **Date**: 2026-01-16 | **Spec**: [specs/001-ai-todo-chatbot/spec.md](specs/001-ai-todo-chatbot/spec.md)
**Input**: Feature specification from `/specs/[001-ai-todo-chatbot]/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Implementation of an AI-powered chatbot that allows users to manage todos through natural language commands. The system will use OpenAI Agents SDK to interpret user intent and MCP tools to perform task operations. All conversation state will be persisted in the Neon PostgreSQL database with a stateless server architecture. The chatbot will integrate with the existing Better Auth authentication system and maintain data isolation between users.

## Technical Context

**Language/Version**: Python 3.14+, TypeScript 5.5
**Primary Dependencies**: FastAPI, SQLModel, OpenAI Agents SDK, Official MCP SDK, OpenAI ChatKit
**Storage**: Neon PostgreSQL (via SQLModel)
**Testing**: pytest for backend, Jest for frontend
**Target Platform**: Linux server (backend), Web browser (frontend)
**Project Type**: web (determines source structure)
**Performance Goals**: 90% of chat responses under 3 seconds, handle 1000 concurrent users
**Constraints**: <200ms p95 for database operations, stateless server architecture, no in-memory conversation state
**Scale/Scope**: Support 10k users with persistent conversations, 100k+ messages stored

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **SDD Compliance**: Specification exists at specs/001-ai-todo-chatbot/spec.md ✓
- **Progressive Enhancement**: Building on Phase-II backend infrastructure ✓
- **Cloud-Native**: Stateless architecture, scalable components ✓
- **Quality Gates**: Unit and integration tests planned ✓
- **Observability**: Structured logging planned ✓
- **Security**: Authentication integration with existing Better Auth system ✓

## Project Structure

### Documentation (this feature)

```text
specs/001-ai-todo-chatbot/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
Phase-III/
├── src/
│   ├── models/
│   │   ├── __init__.py
│   │   ├── task.py
│   │   ├── conversation.py
│   │   └── message.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── task_service.py
│   │   ├── conversation_service.py
│   │   ├── message_service.py
│   │   ├── chat_service.py
│   │   └── mcp_tool_service.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── v1/
│   │   │   ├── __init__.py
│   │   │   ├── router.py
│   │   │   ├── chat.py
│   │   │   └── conversations.py
│   │   └── middleware.py
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── todo_agent.py
│   │   └── agent_config.py
│   ├── mcp/
│   │   ├── __init__.py
│   │   ├── server.py
│   │   ├── tools/
│   │   │   ├── __init__.py
│   │   │   ├── add_task.py
│   │   │   ├── list_tasks.py
│   │   │   ├── complete_task.py
│   │   │   ├── delete_task.py
│   │   │   └── update_task.py
│   │   └── registry.py
│   ├── database.py
│   ├── logging.py
│   └── main.py
├── tests/
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_conversation_service.py
│   │   ├── test_message_service.py
│   │   ├── test_chat_service.py
│   │   └── test_mcp_tools.py
│   ├── integration/
│   │   ├── __init__.py
│   │   ├── test_chat_api.py
│   │   └── test_mcp_integration.py
│   └── conftest.py
└── requirements.txt
```

**Structure Decision**: Following the same structure as Phase-II but adding AI agent components, MCP server implementation, and conversation state management. The backend extends the existing FastAPI + SQLModel architecture with new models for conversations and messages, and new services for chat and agent functionality.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| New project directory | Phase-III requires separate implementation space | Keeping all phases in same codebase would create complexity |
| MCP server integration | Required for AI agent tool calling functionality | Direct database access wouldn't support agent framework requirements |
| Conversation state models | Required for persistent chat history | Existing task model alone wouldn't support chat context |