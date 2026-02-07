# Data Model: Phase-III AI Todo Chatbot

## Extended Entities

### Conversation
Represents a single chat session between a user and the AI assistant.
- **id**: Integer (Primary Key, Auto-increment)
- **user_id**: UUID (Foreign Key to User, required)
- **created_at**: DateTime (ISO 8601 format, required)
- **updated_at**: DateTime (ISO 8601 format, required)
- **title**: String (Generated from first message or user-defined, optional)

### Message
Represents a single message in a conversation (either from user or assistant).
- **id**: Integer (Primary Key, Auto-increment)
- **user_id**: UUID (Foreign Key to User, required)
- **conversation_id**: Integer (Foreign Key to Conversation, required)
- **role**: String (Enum: "user" or "assistant", required)
- **content**: Text (Message content, required)
- **timestamp**: DateTime (ISO 8601 format, required)
- **tool_calls**: JSON (Serialized tool calls made by the assistant, optional)
- **tool_responses**: JSON (Serialized responses from tools, optional)

## Relationships
- **User → Conversations**: One-to-Many (One user has many conversations)
- **Conversation → Messages**: One-to-Many (One conversation has many messages)
- **User → Messages**: One-to-Many (One user has many messages across conversations)

## Validation Rules
- Conversation must belong to a valid user
- Message must belong to a valid conversation
- Message role must be either "user" or "assistant"
- Message content must not be empty
- User can only access their own conversations and messages

## State Transitions
- Conversation: Created when first message is sent, updated when new messages are added
- Message: Created when sent by user or assistant, immutable after creation

## Indexes
- Conversation: Index on user_id for efficient user-based queries
- Message: Composite index on (conversation_id, timestamp) for chronological ordering
- Message: Index on user_id for efficient user-based queries

## Data Migration Strategy
- Extend existing Phase-II database with new Conversation and Message tables
- Preserve all existing Task data and relationships
- Maintain referential integrity with existing User table from Better Auth