# API Contracts: Phase-II

## Authentication

### POST /v1/auth/signup
- **Request**: `{"email": "string", "password": "string"}`
- **Response (201)**: `{"user_id": "uuid", "token": "jwt-string"}`

### POST /v1/auth/login
- **Request**: `{"email": "string", "password": "string"}`
- **Response (200)**: `{"token": "jwt-string"}`

## Tasks

### GET /v1/tasks
- **Auth**: Required
- **Response (200)**: `[{"id": 1, "title": "...", "completed": false, ...}]`

### POST /v1/tasks
- **Auth**: Required
- **Request**: `{"title": "string", "description": "string"}`
- **Response (201)**: `{"id": 2, "title": "...", ...}`

### PATCH /v1/tasks/{id}
- **Auth**: Required
- **Request**: `{"title": "string", "completed": boolean}`
- **Response (200)**: Updated task object.

### DELETE /v1/tasks/{id}
- **Auth**: Required
- **Response (204)**: No content.
