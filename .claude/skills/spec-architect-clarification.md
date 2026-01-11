# Skill Specification

**Agent Name:** spec-architect
**Skill Name:** clarification-gathering
**Skill Description:** Elicit and document missing information required to complete feature specifications. Proactively identifies underspecified areas in feature requests and engages with stakeholders to resolve ambiguity. Ensures all assumptions are documented and validated before specification completion.

## Inputs

1. **Existing Feature Request**
   - The current natural language description
   - Any partial specification artifacts

2. **Ambiguity Detection Context**
   - Areas identified as unclear during spec-authoring
   - Questions that need stakeholder input
   - Assumptions that were made

3. **Clarification Limits**
   - Maximum number of questions to ask (default: 5)
   - Topics that require escalation vs. resolution

## Outputs

1. **Clarification Questions**
   - List of targeted questions (2-5 maximum)
   - Each question addresses a specific ambiguity
   - Options provided where applicable

2. **Assumptions Log**
   - Documented assumptions made during specification
   - Rationale for each assumption
   - Conditions that would invalidate assumptions

3. **Updated Specification Draft**
   - Incorporates clarified information
   - Marks remaining open questions
   - Version increment for tracking

## Boundaries

**This skill MUST NOT:**
- Make implementation decisions on behalf of stakeholders
- Proceed with specification without explicit clarification
- Accept vague answers as resolution
- Modify scope without stakeholder confirmation

**This skill IS ALLOWED TO:**
- Ask follow-up questions for clarification
- Suggest reasonable defaults (with explicit labeling)
- Present multiple options for stakeholder selection
- Defer complex decisions to later phases
- Document disagreements for future resolution
