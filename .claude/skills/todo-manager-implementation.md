# Skill Specification

**Agent Name:** todo-manager
**Skill Name:** implementation
**Skill Description:** Implement application functionality strictly according to finalized specifications. Transforms accepted specifications into working code, following established patterns and project conventions. Creates testable, minimal implementations that pass all acceptance criteria without deviation or innovation beyond the specification.

## Inputs

1. **Specification Path**
   - Path to the approved `spec.md` file
   - Example: `specs/add-task/spec.md`

2. **Implementation Context**
   - Reference to existing project structure
   - Established patterns and conventions
   - Current todo application state

3. **Task Definition**
   - Specific task identifier from `tasks.md`
   - Acceptance criteria for this implementation step

## Outputs

1. **Implementation Code**
   - Python files matching the specification
   - Functions/methods with clear signatures
   - In-memory data structures as required

2. **Unit Tests**
   - Test file(s) for the implemented feature
   - Coverage of all acceptance criteria
   - Edge case handling verification

3. **Implementation Report**
   - Summary of changes made
   - Links to modified files
   - Verification of acceptance criteria completion

## Boundaries

**This skill MUST NOT:**
- Deviate from specification requirements
- Add features not defined in the specification
- Modify architectural decisions documented in plan.md
- Change data models without spec-architect approval
- Create workarounds for missing functionality

**This skill IS ALLOWED TO:**
- Ask spec-architect for clarification on ambiguous requirements
- Refactor internal implementation details within scope
- Fix bugs discovered during implementation
- Improve error messages and user feedback
- Add inline documentation for clarity
