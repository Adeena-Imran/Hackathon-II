---
name: fastapi-rest-design
description: Design FastAPI RESTful endpoints with adherence to Phase-II evolution principles.
version: 1.0.0
---

# FastAPI REST Design Skill

## When to use
Use this skill when designing or modifying FastAPI routes, defining request/response schemas (Pydantic), and establishing API versioning or error handling patterns for the "Evolution of Todo" project.

## Process steps
1.  **Requirement Extraction**: Analyze the spec/plan to identify required endpoints and data shapes.
2.  **Schema Definition**: Create Pydantic models for request bodies and response projections.
3.  **Route Mapping**: Define endpoints using RESTful conventions (VERB `/resource`).
4.  **Error Taxonomy**: Map logical errors to appropriate HTTP status codes (400, 401, 404, etc.).
5.  **Documentation Integration**: Ensure docstrings and standard FastAPI metadata are included for automatic OpenAPI (Swagger) generation.

## Output format
A markdown block containing:
- Endpoint summary (Method, Path, Description)
- Pydantic Model code
- Route implementation example (FastAPI snippet)
- Expected Success/Error Responses

## Example
### Input
> "Design an endpoint to add a new todo task."

### Output
**Endpoint**: `POST /tasks`
**Description**: Creates a new task and returns the created object.

```python
from pydantic import BaseModel
from typing import Optional

class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None

class TaskResponse(TaskCreate):
    id: int
    completed: bool
```

```python
@router.post("/tasks", response_model=TaskResponse, status_code=201)
async def create_task(task: TaskCreate):
    # Implementation logic
    pass
```
