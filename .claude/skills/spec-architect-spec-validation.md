# Skill Specification

**Agent Name:** spec-architect
**Skill Name:** spec-validation
**Skill Description:** Validate existing specifications for completeness, consistency, and adherence to Spec-Kit Plus standards. Reviews specifications for ambiguous language, missing acceptance criteria, architectural conflicts, and gaps in requirements. Ensures all specifications meet quality thresholds before being handed off for implementation planning.

## Inputs

1. **Specification Path**
   - Path to the `spec.md` file to validate
   - Example: `specs/mark-task-complete/spec.md`

2. **Validation Scope**
   - Level of validation to perform:
     - `full`: Complete review against all standards
     - `incremental`: Review only changed sections
     - `acceptance-criteria`: Focus on testability of acceptance criteria

3. **Project Constitution Reference**
   - Path to constitution document (defaults to `.specify/memory/constitution.md`)

## Outputs

1. **Validation Report**
   - List of issues found (if any)
   - Categorized by severity: error, warning, info
   - Specific line references for each issue
   - Suggestions for remediation

2. **Specification Quality Score**
   - Numeric assessment (0-100)
   - Breakdown by category: completeness, clarity, testability, consistency

3. **Pass/Fail Determination**
   - Binary decision: specification is ready or not
   - List of blocking issues that must be resolved

## Boundaries

**This skill MUST NOT:**
- Modify the specification directly
- Approve specifications with unverified requirements
- Ignore contradictions between related specifications
- Accept specifications with untestable acceptance criteria

**This skill IS ALLOWED TO:**
- Suggest specific rewording for ambiguous language
- Recommend additional acceptance criteria
- Request clarification from stakeholders
- Flag potential architectural conflicts for review
- Temporarily approve specifications with documented caveats
