---
name: auth-boundary-enforcement
description: Enforce data isolation and Role-Based Access Control (RBAC) at the service and repository boundaries.
version: 1.0.0
---

# Auth Boundary Enforcement Skill

## When to use
Use this skill when implementing RLS (Row-Level Security) logic in SQLModel, ensuring users can only access their own Todo tasks, and auditing service-layer methods to prevent cross-tenant data leakage.

## Process steps
1.  **Identity Context Binding**: Ensure the authenticated user ID is passed through all layers (API -> Service -> Repo).
2.  **Filter Injection**: Mandate a `user_id` filter on every SQL query involving personal data.
3.  **Ownership Validation**: For mutations (Update/Delete), explicitly verify that the resource being modified belongs to the requesting user.
4.  **Permission Check**: In later phases, verify user roles/permissions before executing privileged actions.
5.  **Audit Logging**: Log unauthorized access attempts to key boundaries.

## Output format
A markdown block containing:
- SQLModel/Repository query pattern showing isolation
- Service-layer validation logic
- Rationale for the enforcement point

## Example
### Input
> "Implement a secure 'delete task' method that prevents deleting other users' tasks."

### Output
```python
# Repository Layer
def delete_task(session: Session, task_id: int, owner_id: str):
    # Ensure query includes owner_id for isolation
    statement = select(Task).where(Task.id == task_id, Task.owner_id == owner_id)
    task = session.exec(statement).first()

    if not task:
        # Prevent distinguishing between "not found" and "not yours" for security
        raise HTTPException(status_code=404, detail="Task not found")

    session.delete(task)
    session.commit()
```
