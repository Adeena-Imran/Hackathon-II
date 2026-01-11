# Data Model: Task Entity

## Task

Represents a single todo item stored in memory.

### Attributes

| Attribute | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| id | int | Yes | Auto-generated | Unique identifier, auto-incremented starting from 1 |
| title | str | Yes | N/A | Required task title (non-empty string) |
| description | str | No | "" | Optional task description (empty string if not provided) |
| completed | bool | No | False | Completion status (False = incomplete, True = complete) |

### Validation Rules

1. **ID Validation**
   - Must be a positive integer
   - Must be unique within the session
   - Auto-generated when task is created

2. **Title Validation**
   - Must be a non-empty string after stripping whitespace
   - Maximum length: 256 characters (reasonable CLI limit)

3. **Description Validation**
   - Must be a string (can be empty)
   - Maximum length: 1000 characters (reasonable limit)

4. **Completed Validation**
   - Must be a boolean value

### State Transitions

| From State | To State | Trigger |
|------------|----------|---------|
| incomplete (default) | complete | User marks task complete |
| complete | incomplete | User marks task incomplete |

### Sample Data

```python
# Incomplete task with description
Task(
    id=1,
    title="Buy groceries",
    description="Get milk, eggs, and bread",
    completed=False
)

# Complete task without description
Task(
    id=2,
    title="Walk the dog",
    description="",
    completed=True
)
```

### Relationships

- **TaskRepository**: Manages collection of Task instances in memory
  - Provides CRUD operations for tasks
  - Handles ID generation and uniqueness
