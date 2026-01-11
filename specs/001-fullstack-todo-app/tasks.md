# Tasks: Phase-II Full-Stack Todo Web Application

**Input**: Design documents from `specs/001-fullstack-todo-app/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1, US2, US3)
- Path conventions: `Phase-II/backend/src/`, `Phase-II/frontend/src/`

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic directory structure

- [X] T001 Create backend and frontend directory structures in Phase-II/
- [X] T002 Initialize FastAPI project with SQLModel dependencies in Phase-II/backend/
- [X] T003 Initialize Next.js 16+ project in Phase-II/frontend/
- [X] T004 [P] Configure environment variable templates (.env.example) for both projects

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

- [X] T005 Setup Neon DB connection and SQLModel engine in Phase-II/backend/src/database.py
- [X] T006 Implement JWT verification middleware in Phase-II/backend/src/api/middleware.py
- [X] T007 [P] Configure Better Auth base setup in Phase-II/frontend/app/api/auth/[...better-auth]/route.ts
- [X] T008 Setup base API routing in Phase-II/backend/src/api/v1/router.py

## Phase 3: User Story 1 - Secure Account Management (Priority: P1) 🎯 MVP

**Goal**: Enable user registration and login with secure session handling

**Independent Test**: Successfully register a user and receive a valid JWT; use JWT to access a protected "me" endpoint.

### Implementation for User Story 1

- [X] T009 [P] [US1] Create User model in Phase-II/backend/src/models/user.py
- [X] T010 [US1] Implement Auth service (signup/login) in Phase-II/backend/src/services/auth_service.py
- [X] T011 [US1] Create Auth routes in Phase-II/backend/src/api/v1/auth.py
- [X] T012 [P] [US1] Create Signup/Login forms in Phase-II/frontend/src/components/auth/AuthForms.tsx
- [X] T013 [US1] Implement Auth context and API client in Phase-II/frontend/src/services/auth_client.ts

**Checkpoint**: User registration and login flows are functional and secure.

## Phase 4: User Story 2 - Persistent Personal Task Management (Priority: P1)

**Goal**: Persistent CRUD for tasks with strict owner isolation

**Independent Test**: Create a task as User A; verify User B cannot see it via API list.

### Implementation for User Story 2

- [X] T014 [P] [US2] Create Task model in Phase-II/backend/src/models/task.py
- [X] T015 [US2] Implement Task repository with user_id filtering in Phase-II/backend/src/services/task_repository.py
- [X] T016 [US2] Implement Task service with isolation enforcement in Phase-II/backend/src/services/task_service.py
- [X] T017 [US2] Create Task CRUD routes in Phase-II/backend/src/api/v1/tasks.py
- [X] T018 [P] [US2] Create TaskList and TaskItem components in Phase-II/frontend/src/components/tasks/
- [X] T019 [US2] Implement Task API client with Bearer token support in Phase-II/frontend/src/services/task_client.ts
- [X] T020 [US2] Assemble Dashboard page in Phase-II/frontend/src/app/dashboard/page.tsx

**Checkpoint**: Authenticated users can fully manage their personal task list.

## Phase 5: User Story 3 - API Access and Security (Priority: P2)

**Goal**: Ensure all operational endpoints are locked behind JWT

**Independent Test**: Verify 401 response for all /v1/tasks/ endpoints when Bearer token is missing.

### Implementation for User Story 3

- [X] T021 [US3] Perform security audit of all FastAPI routes in Phase-II/backend/src/api/v1/
- [X] T022 [US3] Add global exception handler for JWT failures in Phase-II/backend/src/main.py
- [X] T023 [P] [US3] Implement unauthorized redirect logic in Phase-II/frontend/src/middleware.ts

**Checkpoint**: System security is hardened and enforced at both API and UI layers.

## Phase 6: Polish & Cross-Cutting Concerns

- [X] T024 [P] Add structured logging to backend middleware in Phase-II/backend/src/logging.py
- [X] T025 Code cleanup and PEP-8/ESLint pass across full stack
- [X] T026 Final validation of spec acceptance criteria using Phase-II/test_todo_app.py (updated version)

## Dependencies & Execution Order

- **Foundational (Phase 2)**: All tasks in Phase 3+ depend on T005-T008.
- **US2 (Phase 4)**: Backend depends on US1 User model (T009).
- **Parallel opportunities**: Backend and Frontend components within the same Story can be built in parallel once models/interfaces are defined.

## Parallel Example: User Story 1
```bash
# Models and Components can start together:
Task: "Create User model in Phase-II/backend/src/models/user.py"
Task: "Create Signup/Login forms in Phase-II/frontend/src/components/auth/AuthForms.tsx"
```
