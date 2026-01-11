# Skill Specification

**Agent Name:** todo-manager
**Skill Name:** task-verification
**Skill Description:** Execute and verify tasks from the approved `tasks.md` file. Iterates through defined implementation tasks, validates completion criteria, and ensures each task meets the definition of done. Manages the implementation workflow from red (failing tests) to green (passing tests) to refactor (code improvement).

## Inputs

1. **Tasks File Path**
   - Path to `tasks.md` document
   - Example: `specs/add-task/tasks.md`

2. **Task Identifier**
   - Specific task ID to execute
   - Or "all" to process all pending tasks

3. **Workflow Stage**
   - `red`: Create failing tests first
   - `green`: Implement to pass tests
   - `refactor`: Improve code while maintaining test pass

## Outputs

1. **Task Status Update**
   - Completed tasks marked with status
   - Pending tasks remaining
   - Blockers or dependencies identified

2. **Refactored Code** (when applicable)
   - Improved implementation
   - Maintained functionality
   - Enhanced readability or performance

3. **Task Completion Report**
   - Summary of work completed
   - Test results for the task
   - Files modified
   - Next steps

## Boundaries

**This skill MUST NOT:**
- Skip any tasks in the task list
- Mark tasks as complete without verification
- Change task acceptance criteria without approval
- Introduce breaking changes to completed features
- Skip the red-green-refactor workflow

**This skill IS ALLOWED TO:**
- Reorder tasks based on dependencies
- Split complex tasks into smaller units
- Add new tasks discovered during implementation
- Request task modification from spec-architect
- Skip blocked tasks with documented reason
