# Research: Phase-II Full-Stack Evolution

## Decisions

### 1. Technology Stack Selection
- **Backend**: FastAPI with SQLModel. FastAPI's Pydantic-first approach aligns with SDD principles for machine-readable contracts.
- **Frontend**: Next.js 16+ App Router using Server Components by default.
- **Database**: Neon (PostgreSQL) for serverless persistence.
- **Authentication**: Better Auth with JWT for secure multi-tenant isolation.

### 2. Multi-Tenancy Strategy
- **Isolation Level**: Logical isolation using `user_id` as a tenant discriminator in all database queries.
- **Enforcement**: Middleware-level JWT verification to inject `user_id` into the request context.

### 3. API Communication
- **Standard**: JSON-based RESTful API.
- **Security**: Bearer JWT in the Authorization header for all non-public routes.

## Rationale
- FastAPI + SQLModel provides a unified type system between the DB and the API, reducing schema drift.
- Next.js App Router minimizes client-side JS for faster First Contentful Paint.
- Logical isolation in SQLModel is the simplest viable approach for Phase-II that scales to thousands of users.

## Alternatives Considered

### In-Memory vs Persistent Storage
- **In-Memory**: Used in Phase-I. Rejected for Phase-II because persistence is a core success criterion.
- **SQLite**: Rejected for Neon DB (PostgreSQL) to ensure cloud-native readiness as defined in the Constitution.

### Session vs JWT Auth
- **Session-based**: Rejected to support stateless API scaling and potential cross-origin clients in Phase-III.
- **JWT**: Selected for its stateless nature and alignment with the "Cloud-Native & AI Readiness" principle.
