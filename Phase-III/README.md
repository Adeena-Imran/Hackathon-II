# Phase-III: AI-Powered Todo Chatbot

This phase implements an AI-powered chatbot that allows users to manage their todo lists through natural language commands. The system uses OpenAI's API with MCP tools to securely interact with the database while maintaining a stateless server architecture.

## Features

- Natural language todo management (add, list, complete, update, delete tasks)
- Persistent conversation history with title generation
- Secure user isolation and authentication
- MCP (Model Context Protocol) tools for database operations
- Rate limiting and input sanitization
- Conversation history display and switching

## Prerequisites

- Python 3.9+
- Node.js 18+ (for frontend development)
- PostgreSQL database
- OpenAI API key
- Completed Phase-I and Phase-II setup

## Setup Instructions

### Backend Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

Required environment variables:
- `DATABASE_URL`: PostgreSQL database URL
- `OPENAI_API_KEY`: OpenAI API key
- `JWT_SECRET`: Secret for JWT token verification (should match Phase-II)

3. Run database migrations:
```bash
# Create and run migrations to set up tables and indexes
python -m src.database.setup
```

4. Start the backend server:
```bash
uvicorn src.main:app --reload --port 8002
```

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Set up environment variables:
```bash
cp .env.local.example .env.local
# Edit with your API endpoints
```

4. Start the development server:
```bash
npm run dev
```

## API Endpoints

### Chat Endpoints
- `POST /api/v1/chat/{user_id}` - Send a message to the AI assistant
- `GET /api/v1/conversations/{user_id}` - Get user's conversations
- `GET /api/v1/conversations/{user_id}/{conversation_id}` - Get specific conversation

### Authentication
All endpoints require a valid JWT token in the Authorization header:
```
Authorization: Bearer {jwt_token}
```

## Environment Variables

### Backend (.env)
- `DATABASE_URL`: Database connection string (PostgreSQL)
- `OPENAI_API_KEY`: OpenAI API key for AI functionality
- `JWT_SECRET`: JWT secret for token verification (should match Phase-II)
- `OPENAI_MODEL`: OpenAI model to use (default: gpt-4-turbo-preview)
- `RATE_LIMIT_MAX_REQUESTS`: Max requests per user per window (default: 10)
- `RATE_LIMIT_WINDOW_SECONDS`: Rate limit window in seconds (default: 60)

### Frontend (.env.local)
- `NEXT_PUBLIC_API_BASE_URL`: Base URL for backend API
- `NEXT_PUBLIC_AUTH_ENABLED`: Whether authentication is enabled

## Architecture

### Backend Architecture
```
Frontend → API Gateway → Authentication Middleware → Rate Limiter → Chat Service → AI Agent → MCP Tools → Database
```

### Key Components
- **Chat Service**: Orchestrates conversation flow and context management
- **AI Agent**: Processes natural language using OpenAI API
- **MCP Server**: Handles MCP tool registration and execution
- **MCP Tools**: Secure database operations wrapped as functions
- **Conversation Service**: Manages conversation persistence
- **Message Service**: Handles message storage and retrieval

### Security Features
- User isolation through UUID validation
- Input sanitization to prevent injection attacks
- Rate limiting to prevent abuse
- JWT token validation for all requests
- MCP tools ensure secure database access

## Development

### Running Tests
```bash
# Unit tests
pytest tests/unit/

# Integration tests
pytest tests/integration/

# All tests
pytest
```

### Adding New MCP Tools
1. Create a new tool in `src/mcp/tools/`
2. Register it with the MCP server in `src/mcp/server.py`
3. Add it to the agent's available tools in `src/agents/agent_config.py`

### Frontend Components
- `src/app/chat/page.tsx`: Main chat interface with conversation history
- MCP tool calls are displayed with expandable details

## Troubleshooting

### Common Issues
- **OpenAI API errors**: Verify your API key and model availability
- **Authentication failures**: Ensure JWT secret matches Phase-II configuration
- **Database connection errors**: Check DATABASE_URL and ensure PostgreSQL is running
- **Rate limit exceeded**: Wait before sending more requests or adjust rate limit settings

### Debugging MCP Tools
MCP tool calls and responses are logged in the chat interface for debugging.

### Performance
- Conversation history is limited to prevent token limits
- Database indexes are created for efficient queries
- Rate limiting prevents server overload

## End-to-End Testing

The system supports comprehensive end-to-end testing:
1. User authentication and authorization
2. Natural language command processing
3. MCP tool execution and database operations
4. Conversation persistence across sessions
5. Rate limiting and security measures

## Production Deployment

For production deployment:
1. Use environment variables for configuration
2. Implement proper logging and monitoring
3. Set up a reverse proxy (nginx, Apache)
4. Configure SSL certificates
5. Set up a process manager (PM2, systemd)
6. Monitor rate limits and adjust as needed