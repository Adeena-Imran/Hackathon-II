# Quickstart: Phase-II Full-Stack Todo App

## Environment Setup

### Backend
1. Navigate to `.Phase-II/backend`.
2. Install dependencies: `pip install -r requirements.txt`.
3. Set environment variables in `.env`:
   ```text
   NEON_DATABASE_URL=your_neon_url
   BETTER_AUTH_SECRET=your_secret
   JWT_SECRET=your_jwt_secret
   ```
4. Start the server: `fastapi dev src/main.py`.

### Frontend
1. Navigate to `.Phase-II/frontend`.
2. Install dependencies: `npm install`.
3. Set environment variables in `.env.local`:
   ```text
   NEXT_PUBLIC_API_URL=http://localhost:8000/v1
   ```
4. Start the dev server: `npm run dev`.

## Running Tests
- **Backend**: `pytest tests/`
- **Frontend**: `npm test`
- **End-to-End**: `npx playwright test`
