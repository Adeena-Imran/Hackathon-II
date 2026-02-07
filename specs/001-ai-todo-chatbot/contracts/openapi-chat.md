# API Contracts: Phase-III Chat API

## Chat Endpoint

### POST /v1/chat/{user_id}

Initiates or continues a conversation with the AI chatbot.

**Authentication**: Bearer JWT token (via Better Auth)

**Request Body**:
```json
{
  "conversation_id": 123,
  "message": "Add buy groceries to my list",
  "timestamp": "2026-01-16T10:30:00Z"
}
```

**Request Parameters**:
- `user_id`: UUID (Path parameter, required) - The authenticated user's ID
- `conversation_id`: Integer (Optional) - Existing conversation to continue, creates new if omitted
- `message`: String (Required) - The user's natural language message
- `timestamp`: DateTime (Optional) - Timestamp of message, defaults to current time

**Response (200 OK)**:
```json
{
  "conversation_id": 123,
  "response": "I've added 'buy groceries' to your task list.",
  "tool_calls": [
    {
      "name": "add_task",
      "arguments": {
        "title": "buy groceries",
        "description": "",
        "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
      }
    }
  ],
  "timestamp": "2026-01-16T10:30:05Z"
}
```

**Response Fields**:
- `conversation_id`: Integer - ID of the conversation (newly created or continued)
- `response`: String - The AI assistant's natural language response
- `tool_calls`: Array - List of MCP tools called during processing (optional)
- `timestamp`: DateTime - When the response was generated

**Error Responses**:
- `400 Bad Request`: Invalid request parameters or malformed JSON
- `401 Unauthorized`: Missing or invalid JWT token
- `403 Forbidden`: User attempting to access another user's conversation
- `404 Not Found`: Conversation ID provided but not found for this user
- `500 Internal Server Error`: Server error during AI processing

## Conversation Endpoints

### GET /v1/conversations/{user_id}

Retrieves all conversations for a user.

**Authentication**: Bearer JWT token (via Better Auth)

**Response (200 OK)**:
```json
[
  {
    "id": 123,
    "title": "Grocery and household tasks",
    "created_at": "2026-01-16T09:00:00Z",
    "updated_at": "2026-01-16T10:30:05Z"
  }
]
```

### GET /v1/conversations/{user_id}/{conversation_id}

Retrieves messages in a specific conversation.

**Authentication**: Bearer JWT token (via Better Auth)

**Response (200 OK)**:
```json
{
  "conversation_id": 123,
  "messages": [
    {
      "id": 456,
      "role": "user",
      "content": "Add buy groceries to my list",
      "timestamp": "2026-01-16T10:30:00Z"
    },
    {
      "id": 457,
      "role": "assistant",
      "content": "I've added 'buy groceries' to your task list.",
      "timestamp": "2026-01-16T10:30:05Z",
      "tool_calls": [
        {
          "name": "add_task",
          "arguments": {
            "title": "buy groceries",
            "description": "",
            "user_id": "a1b2c3d4-e5f6-7890-1234-567890abcdef"
          }
        }
      ]
    }
  ]
}
```

## MCP Tool Contracts

### add_task Tool
**Function Signature**: `add_task(title: string, description: string = "", user_id: UUID) -> Task`
**Purpose**: Creates a new task in the user's task list
**Called by**: AI agent when user requests to add/create/remember tasks

### list_tasks Tool
**Function Signature**: `list_tasks(user_id: UUID) -> List[Task]`
**Purpose**: Retrieves all tasks for the user
**Called by**: AI agent when user requests to see/show/list/pending/completed tasks

### complete_task Tool
**Function Signature**: `complete_task(task_id: integer, user_id: UUID) -> Task`
**Purpose**: Marks a task as complete
**Called by**: AI agent when user requests to complete/done/finish a task

### delete_task Tool
**Function Signature**: `delete_task(task_id: integer, user_id: UUID) -> boolean`
**Purpose**: Removes a task from the user's list
**Called by**: AI agent when user requests to delete/remove/cancel a task

### update_task Tool
**Function Signature**: `update_task(task_id: integer, user_id: UUID, title: string = None, description: string = None, completed: boolean = None) -> Task`
**Purpose**: Modifies an existing task
**Called by**: AI agent when user requests to change/update/rename a task