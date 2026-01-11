---

description: "Task list for In-Memory Python Console Todo Application"
---

# Tasks: In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/001-todo-app/`
**Prerequisites**: plan.md, spec.md, data-model.md, quickstart.md

**Tests**: Not explicitly requested in feature specification. Tests are included as optional for validation.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Single project**: `src/`, `tests/` at repository root
- All paths assume single project structure per plan.md

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [x] T001 Create project directory structure per implementation plan in src/models/, src/services/, src/cli/, src/lib/, tests/unit/, tests/integration/
- [x] T002 Create __init__.py files for all Python packages in src/models/__init__.py, src/services/__init__.py, src/cli/__init__.py, src/lib/__init__.py, tests/unit/__init__.py, tests/integration/__init__.py

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**CRITICAL**: No user story work can begin until this phase is complete

- [x] T003 [P] Create Task dataclass in src/models/task.py with id, title, description, completed fields and __post_init__ validation
- [x] T004 [P] Implement TaskRepository class in src/services/task_repository.py with in-memory task storage, add(), get(), get_all(), update(), delete(), mark_complete(), mark_incomplete() methods
- [x] T005 [P] Implement TaskService class in src/services/task_service.py that wraps TaskRepository with business logic

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Add and List Tasks (Priority: P1) 🎯 MVP

**Goal**: Users can add new tasks with title and optional description, then view all tasks in memory

**Independent Test**: Can be fully tested by adding tasks with `add` command and viewing them with `list` command to verify ID, title, description, and completion status display correctly

### Tests for User Story 1 (OPTIONAL)

> **NOTE: Write these tests FIRST, ensure they FAIL before implementation**

- [ ] T006 [P] [US1] Unit test for Task dataclass in tests/unit/test_task.py
- [ ] T007 [P] [US1] Unit test for TaskRepository in tests/unit/test_task_repository.py
- [ ] T008 [P] [US1] Integration test for add command in tests/integration/test_add_command.py

### Implementation for User Story 1

- [x] T009 [P] [US1] Implement add command handler in src/cli/commands/add.py with argparse for title and description arguments
- [x] T010 [P] [US1] Implement list command handler in src/cli/commands/list.py to display all tasks with ID, title, description, completion status
- [x] T011 [US1] Register add and list commands in src/cli/app.py main application

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. Users can add tasks and list them.

---

## Phase 4: User Story 2 - Update and Delete Tasks (Priority: P1)

**Goal**: Users can modify task details and remove tasks permanently by ID

**Independent Test**: Can be fully tested by creating tasks, updating their title/description, and deleting them to verify changes persist correctly

### Tests for User Story 2 (OPTIONAL)

- [ ] T012 [P] [US2] Unit test for update operations in tests/unit/test_update_operations.py
- [ ] T013 [P] [US2] Integration test for update command in tests/integration/test_update_command.py
- [ ] T014 [P] [US2] Integration test for delete command in tests/integration/test_delete_command.py

### Implementation for User Story 2

- [x] T015 [P] [US2] Implement update command handler in src/cli/commands/update.py with argparse for task ID, optional title, optional description
- [x] T016 [P] [US2] Implement delete command handler in src/cli/commands/delete.py with argparse for task ID
- [x] T017 [US2] Register update and delete commands in src/cli/app.py main application

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Mark Tasks Complete/Incomplete (Priority: P1)

**Goal**: Users can toggle task completion status to track progress

**Independent Test**: Can be fully tested by creating tasks and toggling their completion status to verify status changes are reflected in task listings

### Tests for User Story 3 (OPTIONAL)

- [ ] T018 [P] [US3] Unit test for completion status toggle in tests/unit/test_completion_status.py
- [ ] T019 [P] [US3] Integration test for complete command in tests/integration/test_complete_command.py
- [ ] T020 [P] [US3] Integration test for incomplete command in tests/integration/test_incomplete_command.py

### Implementation for User Story 3

- [x] T021 [P] [US3] Implement complete command handler in src/cli/commands/complete.py with argparse for task ID
- [x] T022 [P] [US3] Implement incomplete command handler in src/cli/commands/incomplete.py with argparse for task ID
- [x] T023 [US3] Register complete and incomplete commands in src/cli/app.py main application

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [x] T024 [P] Add main entry point in src/__main__.py for `python -m src` execution
- [x] T025 [P] Create README.md with installation and usage instructions at repository root
- [ ] T026 [P] Update CLAUDE.md with project-specific guidance and agent responsibilities
- [ ] T027 Run quickstart.md validation - verify all commands from quickstart.md work as expected
- [ ] T028 [P] Run all tests and verify no failures

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
- **Polish (Final Phase)**: Depends on all user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Can be done in parallel with US1
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Can be done in parallel with US1, US2

### Within Each User Story

- Foundational tasks (Task, TaskRepository, TaskService) must complete first
- Tests should be written before implementation (TDD recommended)
- Command handlers are independent and can be done in parallel
- Story complete before moving to Polish phase

### Parallel Opportunities

- All Foundational tasks marked [P] can run in parallel (T003, T004, T005)
- All command implementations within a user story can run in parallel
- Different user stories can be worked on in parallel after Phase 2
- All Polish tasks marked [P] can run in parallel

---

## Parallel Example

```bash
# Launch all Foundational tasks in parallel:
Task: "Create Task dataclass in src/models/task.py"
Task: "Implement TaskRepository in src/services/task_repository.py"
Task: "Implement TaskService in src/services/task_service.py"

# Launch all command handlers for User Story 1 in parallel:
Task: "Implement add command in src/cli/commands/add.py"
Task: "Implement list command in src/cli/commands/list.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test add and list commands work
5. Deploy/demo if ready with basic task creation and viewing

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Polish phase → Final deliverable

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 (add/list commands)
   - Developer B: User Story 2 (update/delete commands)
   - Developer C: User Story 3 (complete/incomplete commands)
3. Stories complete and integrate independently
4. One developer handles Polish phase while others review

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing (TDD approach recommended)
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence
