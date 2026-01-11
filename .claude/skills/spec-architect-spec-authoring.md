# Skill Specification

**Agent Name:** spec-architect
**Skill Name:** spec-authoring
**Skill Description:** Author and refine feature specifications for the todo application following Spec-Kit Plus methodology. Creates detailed, unambiguous requirements documents that define feature scope, acceptance criteria, constraints, and user workflows. This skill ensures specifications are complete, testable, and ready for implementation planning.

## Inputs

1. **Feature Request**
   - Natural language description of desired functionality
   - Example: "Allow users to mark tasks as complete or incomplete"

2. **Feature Name**
   - Single kebab-case identifier for the feature
   - Example: `mark-task-complete`

3. **Context**
   - Current project phase and existing specifications
   - Reference to any related features or dependencies

## Outputs

1. **Specification Document** (`specs/<feature-name>/spec.md`)
   - YAML front-matter with feature metadata
   - Clear feature description and objectives
   - Detailed requirements (functional and non-functional)
   - Acceptance criteria (given-when-then format)
   - Explicit constraints and boundaries
   - User stories or workflow descriptions

2. **Prompt History Record** (`history/prompts/<feature-name>/<ID>-<slug>.spec.prompt.md`)
   - Captures the original user prompt verbatim
   - Records architectural decisions made during specification
   - Links to generated artifacts

## Boundaries

**This skill MUST NOT:**
- Write or generate application code
- Create implementation plans (use plan-generation skill)
- Break established architectural patterns without explicit approval
- Include speculative features beyond current phase scope
- Modify existing specifications without proper version control
- Make implementation decisions that belong to todo-manager

**This skill IS ALLOWED TO:**
- Ask clarifying questions to resolve ambiguity
- Propose multiple implementation approaches for consideration
- Suggest future enhancements as out-of-scope items
- Validate specifications against project constitution
