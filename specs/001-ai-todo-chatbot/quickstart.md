# Quickstart: Phase-III AI Todo Chatbot

## Prerequisites
- Python 3.14+ installed
- Node.js 18+ installed
- Access to Neon PostgreSQL database
- OpenAI API key
- Better Auth configured from Phase-II

## Environment Setup

### Backend Configuration
1. Navigate to the Phase-III directory: `cd Phase-III`
2. Install Python dependencies: `pip install -r requirements.txt`
3. Set environment variables in `.env`:
   ```text
   NEON_DATABASE_URL=your_neon_postgres_connection_string
   OPENAI_API_KEY=your_openai_api_key
   BETTER_AUTH_SECRET=from_phase_ii
   ```

### Frontend Configuration
1. Navigate to the frontend directory: `cd Phase-III/frontend`
2. Install dependencies: `npm install`
3. Set environment variables in `.env.local`:
   ```text
   NEXT_PUBLIC_API_URL=http://localhost:8000/v1
   NEXT_PUBLIC_OPENAI_API_KEY=your_openai_api_key
   ```

## Running Locally

### Backend (Phase-III API)
1. Start the backend server: `uvicorn src.main:app --reload --port 8000`
2. The chat API will be available at `http://localhost:8000/v1/chat/{user_id}`

### Frontend (Chat Interface)
1. From the frontend directory, run: `npm run dev`
2. Access the chat interface at `http://localhost:3001`

## Database Setup
1. Run database migrations: `python -m src.database migrate`
2. The new Conversation and Message tables will be created alongside existing Phase-II tables

## Testing the Chatbot
1. Authenticate using the existing Better Auth system
2. Send a message like "Add buy groceries to my list" to the chat endpoint
3. The AI agent will process your request and respond accordingly
4. Check the database to verify conversation history is persisted

## MCP Server Integration
The MCP server will automatically start when the backend runs, providing the required tools for the AI agent:
- add_task
- list_tasks
- complete_task
- delete_task
- update_task

## Troubleshooting
- If chat responses are slow, verify your OpenAI API key is valid and has sufficient quota
- If conversations aren't persisting, check the database connection string
- If authentication fails, ensure the Better Auth configuration matches Phase-II