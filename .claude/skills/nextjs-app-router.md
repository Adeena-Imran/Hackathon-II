---
name: nextjs-app-router
description: Design and implement Next.js App Router structures with Server Components and optimal routing patterns.
version: 1.0.0
---

# Next.js App Router Skill

## When to use
Use this skill when defining the file-based routing structure, deciding between Client and Server Components, implementing layouts/templates, and managing server-side data fetching patterns for the "Evolution of Todo" frontend.

## Process steps
1.  **Route Mapping**: Translate feature requirements into `app/` directory nested routes and dynamic segments.
2.  **Component Strategy**: Default to Server Components for performance; identify leaf nodes requiring `use client` for interactivity.
3.  **Layout Design**: Define shared UI patterns using `layout.tsx` to maintain state and visual consistency across navigation.
4.  **Loading & Error States**: Implement standard `loading.tsx` and `error.tsx` handlers for robust user experience.
5.  **Metadata & SEO**: Configure static and dynamic metadata for headers and social sharing.

## Output format
A markdown block containing:
- Directory structure (tree view)
- Component code (TypeScript/TSX)
- Rationale for Server vs. Client component choice

## Example
### Input
> "Create a layout and task list page for the dashboard."

### Output
**Structure**:
```text
app/
  dashboard/
    layout.tsx
    tasks/
      page.tsx
```

**Implementation**:
```tsx
// app/dashboard/tasks/page.tsx (Server Component)
import { TaskList } from "@/components/TaskList";

export default async function TasksPage() {
  const tasks = await fetchTasks(); // Server-side fetch
  return <TaskList initialTasks={tasks} />;
}
```
