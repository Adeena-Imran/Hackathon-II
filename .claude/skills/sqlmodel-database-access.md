---
name: sqlmodel-database-access
description: Implement data persistence using SQLModel and Neon DB integration patterns.
version: 1.0.0
---

# SQLModel Database Access Skill

## When to use
Use this skill when defining database schemas, implementing repository patterns, managing sessions, and performing CRUD operations against the Neon PostgreSQL database.

## Process steps
1.  **Model Definition**: Create SQLModel classes that serve as both database tables and Pydantic models.
2.  **Relationship Mapping**: Define foreign keys and `Relationship` attributes for the Todo evolution (e.g., tasks, users).
3.  **Session Management**: Use dependency injection patterns to manage `Session` lifecycle in FastAPI.
4.  **Migration Preparation**: Ensure models are compatible with Alembic or Neon migration tools.
5.  **Query Optimization**: Implement efficient queries using SQLModel/SQLAlchemy `select`, `where`, and `exec`.

## Output format
A markdown block containing:
- SQLModel Table definition
- CRUD method implementation (e.g., `get_task`, `create_task`)
- Database session usage example

## Example
### Input
> "Create a SQLModel for the Task table with Neon DB compatibility."

### Output
```python
from sqlmodel import SQLModel, Field
from typing import Optional

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str = Field(index=True)
    description: Optional[str] = None
    completed: bool = Field(default=False)
```

```python
from sqlmodel import Session, select

def get_tasks(session: Session):
    return session.exec(select(Task)).all()
```
