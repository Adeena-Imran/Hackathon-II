---
name: frontend-api-integration
description: Implement type-safe communication between the Next.js frontend and FastAPI backend.
version: 1.0.0
---

# Frontend API Integration Skill

## When to use
Use this skill when creating API client logic, defining TypeScript interfaces that mirror backend schemas, and implementing Server Actions or data mutation patterns.

## Process steps
1.  **Type Extraction**: Create TypeScript interfaces/types based on the backend Pydantic models (from `fastapi-rest-design`).
2.  **Client Implementation**: Create fetch wrappers or use libraries (like TanStack Query) to handle API calls.
3.  **Mutation Pattern**: Implement Server Actions for data changes (Create, Update, Delete) to leverage Next.js caching and revalidation.
4.  **Error Handling**: Handle network failures and backend validation errors (422) with user-friendly feedback.
5.  **Environment Management**: Ensure backend URLs are managed through environment variables.

## Output format
A markdown block containing:
- TypeScript Interface definitions
- API Fetch client or Server Action code
- Usage example in a component

## Example
### Input
> "Implement a Server Action to toggle a task's completion status."

### Output
```typescript
// types/todo.ts
export interface Task {
  id: number;
  title: str;
  completed: boolean;
}

// app/actions/todo.ts
"use server";
import { revalidatePath } from "next/cache";

export async function toggleTask(id: number, currentStatus: boolean) {
  await fetch(`${process.env.API_URL}/tasks/${id}`, {
    method: "PATCH",
    body: JSON.stringify({ completed: !currentStatus }),
  });
  revalidatePath("/dashboard");
}
```
