# Tasks: Phase-III AI Todo Chatbot

**Input**: Design documents from `specs/001-ai-todo-chatbot/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: User story identifier (US1, US2, US3) mapped from spec.md

---

## Phase 1: Setup & Project Initialization

- [ ] T001 Create Phase-III directory structure with src/, tests/, and requirements.txt
- [ ] T002 Initialize Phase-III requirements.txt with FastAPI, SQLModel, OpenAI Agents SDK, Official MCP SDK, and OpenAI ChatKit dependencies
- [ ] T003 Create Phase-III README.md with setup instructions referencing Phase-I and Phase-II patterns
- [ ] T004 Set up Phase-III main.py with basic FastAPI app structure following Phase-II patterns

## Phase 2: Foundational Components

- [ ] T005 Create database models for Conversation and Message following SQLModel patterns from Phase-II
- [ ] T006 [P] Update existing Task model to support user_id relationship for data isolation
- [ ] T007 Create conversation_service.py with create, get, and update methods
- [ ] T008 [P] Create message_service.py with create, list, and retrieval methods
- [ ] T009 Create task_service.py extending Phase-II functionality with user_id validation
- [ ] T010 [P] Create database connection and session management following Phase-II patterns
- [ ] T011 Set up authentication middleware using Better Auth from Phase-II
- [ ] T012 [P] Create logging configuration following Phase-II patterns

## Phase 3: User Story 1 - Natural Language Todo Management

**Goal**: Enable users to interact with their todo list using natural language commands through an AI chatbot that interprets requests and performs task operations.

**Independent Test**: Can be tested by logging in and sending natural language commands like "Add buy groceries to my list" and verifying that a task is created, or "Mark task 1 as complete" and verifying the task status updates.

### US1 - Models & Data Layer
- [ ] T013 [US1] Create Message model with user_id, conversation_id, role, content, and timestamps
- [ ] T014 [US1] Create Conversation model with user_id and timestamps
- [ ] T015 [US1] Implement database migration for new Conversation and Message tables

### US1 - Service Layer
- [ ] T016 [US1] Implement message_service.py with create_message, get_messages_by_conversation, and append_message methods
- [ ] T017 [US1] Implement conversation_service.py with create_conversation, get_conversation, and update_conversation methods
- [ ] T018 [US1] Enhance task_service.py to include user validation for all operations

### US1 - MCP Tools Foundation
- [ ] T019 [US1] Create mcp/ directory structure with server.py and tools/ subdirectory
- [ ] T020 [US1] Implement MCP server foundation using Official MCP SDK
- [ ] T021 [US1] Create mcp_tool_service.py to bridge MCP tools with database operations

### US1 - Individual MCP Tools
- [ ] T022 [US1] [P] Create add_task MCP tool following OpenAI function calling format
- [ ] T023 [US1] [P] Create list_tasks MCP tool following OpenAI function calling format
- [ ] T024 [US1] [P] Create complete_task MCP tool following OpenAI function calling format
- [ ] T025 [US1] [P] Create delete_task MCP tool following OpenAI function calling format
- [ ] T026 [US1] [P] Create update_task MCP tool following OpenAI function calling format

### US1 - AI Agent Configuration
- [ ] T027 [US1] Create agents/ directory with todo_agent.py and agent_config.py
- [ ] T028 [US1] Implement OpenAI agent configuration with tool registration
- [ ] T029 [US1] Configure agent to recognize natural language patterns for task operations

### US1 - Chat API Endpoint
- [ ] T030 [US1] Create chat API endpoint at POST /v1/chat/{user_id} following Phase-II API patterns
- [ ] T031 [US1] Implement request validation for user authentication and message content
- [ ] T032 [US1] Implement conversation history loading and appending logic
- [ ] T033 [US1] Integrate AI agent with MCP tools in the chat endpoint
- [ ] T034 [US1] Implement response formatting with tool call information

### US1 - Basic Frontend Integration
- [ ] T035 [US1] Set up frontend directory structure in Phase-III/frontend
- [ ] T036 [US1] Initialize frontend with OpenAI ChatKit dependencies
- [ ] T037 [US1] Create basic chat interface connecting to backend API

### US1 - Testing
- [ ] T038 [US1] Write unit tests for conversation_service.py methods
- [ ] T039 [US1] Write unit tests for message_service.py methods
- [ ] T040 [US1] Write integration tests for the chat API endpoint
- [ ] T041 [US1] Write tests for MCP tool functionality

## Phase 4: User Story 2 - Conversation State Persistence

**Goal**: Ensure conversation state maintains context across multiple requests, allowing natural, flowing interactions without repetition, with persistence across server restarts.

**Independent Test**: Can be tested by starting a conversation in one session, closing the browser, and returning to see if the conversation history is restored when continuing the chat.

### US2 - Database & Persistence
- [ ] T042 [US2] Enhance Message model with tool_calls and tool_responses fields for storing AI interactions
- [ ] T043 [US2] Add conversation title generation based on initial messages
- [ ] T044 [US2] Implement efficient conversation history retrieval with pagination

### US2 - Conversation Orchestration
- [ ] T045 [US2] Create chat_service.py for orchestrating the conversation flow
- [ ] T046 [US2] Implement stateless conversation loading from database before each interaction
- [ ] T047 [US2] Create conversation context reconstruction for AI agent
- [ ] T048 [US2] Implement conversation state serialization for agent context

### US2 - API Endpoints for Conversation Management
- [ ] T049 [US2] Create GET /v1/conversations/{user_id} endpoint to list user conversations
- [ ] T050 [US2] Create GET /v1/conversations/{user_id}/{conversation_id} to retrieve conversation history
- [ ] T051 [US2] Implement conversation continuation logic in chat endpoint

### US2 - Frontend Enhancements
- [ ] T052 [US2] Implement conversation history display in frontend
- [ ] T053 [US2] Add conversation switching functionality in frontend
- [ ] T054 [US2] Create conversation list sidebar in frontend

### US2 - Testing
- [ ] T055 [US2] Write tests for conversation persistence across server restarts
- [ ] T056 [US2] Test conversation context restoration functionality
- [ ] T057 [US2] Test conversation history retrieval with proper user isolation

## Phase 5: User Story 3 - MCP Tool Integration

**Goal**: Ensure AI agent uses MCP tools for all task operations to maintain consistent, secure, and auditable database interactions while preserving stateless server architecture.

**Independent Test**: Can be tested by monitoring MCP tool calls triggered by various chat commands and verifying they map correctly to intended task operations.

### US3 - MCP Infrastructure
- [ ] T058 [US3] Implement MCP tool registry for centralized tool management
- [ ] T059 [US3] Create standardized MCP tool schemas following OpenAI function calling format
- [ ] T060 [US3] Implement MCP tool validation and error handling

### US3 - Tool-to-Database Mapping
- [ ] T061 [US3] Create secure mapping between MCP tools and authenticated user operations
- [ ] T062 [US3] Implement user isolation in all MCP tool operations
- [ ] T063 [US3] Add proper error propagation from database operations to MCP tools

### US3 - AI Agent Integration
- [ ] T064 [US3] Enhance AI agent to properly handle tool execution results
- [ ] T065 [US3] Implement tool call logging for audit and debugging purposes
- [ ] T066 [US3] Add retry logic for failed tool calls

### US3 - Tool Behavior Configuration
- [ ] T067 [US3] Configure add_task tool to handle natural language variations for creation
- [ ] T068 [US3] Configure list_tasks tool to handle various query formulations
- [ ] T069 [US3] Configure complete_task tool to handle different completion phrasings
- [ ] T070 [US3] Configure delete_task tool to handle removal variations
- [ ] T071 [US3] Configure update_task tool to handle modification requests

### US3 - Testing
- [ ] T072 [US3] Write integration tests for MCP tool execution flow
- [ ] T073 [US3] Test tool-to-database mapping with proper user isolation
- [ ] T074 [US3] Test error handling and propagation in MCP tools

## Phase 6: Polish & Cross-Cutting Concerns

### Error Handling & Edge Cases
- [ ] T075 Handle malformed or ambiguous user commands with appropriate clarification requests
- [ ] T076 Implement concurrent request handling with proper queuing for same user
- [ ] T077 Add graceful degradation when AI model is temporarily unavailable
- [ ] T078 Implement conversation history truncation for token limit management
- [ ] T079 Handle attempts to modify non-existent tasks with appropriate user feedback

### Security & Validation
- [ ] T080 Implement rate limiting for chat endpoints
- [ ] T081 Add input sanitization for user messages
- [ ] T082 Verify user isolation in all data access patterns
- [ ] T083 Add proper authentication validation to all endpoints

### Performance & Optimization
- [ ] T084 Add database indexes for efficient conversation and message queries
- [ ] T085 Implement caching for frequently accessed data where appropriate
- [ ] T086 Add performance monitoring for chat response times

### Documentation & Environment
- [ ] T087 Update README.md with Phase-III specific setup instructions
- [ ] T088 Add environment variable documentation for Phase-III
- [ ] T089 Create API documentation for new endpoints
- [ ] T090 Add troubleshooting guide for common Phase-III issues

### Final Testing
- [ ] T091 Conduct end-to-end testing of all user stories
- [ ] T092 Perform security testing for user data isolation
- [ ] T093 Test stateless architecture resilience with server restarts
- [ ] T094 Validate all success criteria from the specification

---

## Dependencies

- **US2 depends on**: US1 (requires conversation and message models to be established)
- **US3 depends on**: US1 (requires MCP infrastructure to be in place)

## Parallel Execution Opportunities

- **MCP Tools**: T022-T026 can run in parallel as each tool is independent
- **Services**: T016, T017, T018 can run in parallel as they operate on different entities
- **Frontend**: T035-T037 can run in parallel with backend development
- **API Endpoints**: T049-T051 can run in parallel with service implementations

## Implementation Strategy

1. **MVP Scope**: Focus on US1 tasks (T001-T041) for initial working chatbot
2. **Incremental Delivery**: Add US2 (conversation persistence) in second iteration
3. **Advanced Features**: Add US3 (full MCP integration) in third iteration
4. **Polish Phase**: Complete cross-cutting concerns in final phase