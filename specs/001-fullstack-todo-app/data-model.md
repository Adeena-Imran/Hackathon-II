# Data Model: Phase-II Todo Evolution

## Entities

### User
Represents an authenticated user in the system.
- **id**: UUID (Primary Key)
- **email**: String (Unique, Indexed)
- **hashed_password**: String
- **created_at**: DateTime (Standard ISO 8601)

### Task
Represents an individual todo item.
- **id**: Integer (Primary Key, Auto-increment)
- **title**: String (Required)
- **description**: String (Optional)
- **completed**: Boolean (Default: False)
- **user_id**: UUID (Foreign Key to User.id, Indexed)
- **created_at**: DateTime
- **updated_at**: DateTime

## Relationships
- **User (1) <---> Task (N)**: A user can have many tasks. A task belongs to exactly one user.

## Validation Rules
- **Title**: MUST not be empty.
- **User Isolation**: Every database query MUST fetch or modify data where `user_id == current_user_id`.
