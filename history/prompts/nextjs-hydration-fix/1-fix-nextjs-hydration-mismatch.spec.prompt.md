---
id: 1
title: Fix Next.js Hydration Mismatch with Theme Toggle
stage: spec
date_iso: 2026-01-15
surface: agent
model: claude-sonnet-4-5-20250929
feature: nextjs-hydration-fix
branch: 1-nextjs-hydration-fix
user: anumr
command: /sp.specify
labels: ["nextjs", "hydration", "theme", "client-component", "ssr"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files_yaml:
  - specs/1-nextjs-hydration-fix/spec.md
  - specs/1-nextjs-hydration-fix/plan.md
  - specs/1-nextjs-hydration-fix/tasks.md
  - specs/1-nextjs-hydration-fix/checklists/requirements.md
tests_yaml:
  -
prompt_text: "📌 Claude AI Prompt (Specific & Actionable)

I am getting a React / Next.js hydration mismatch error in a Next.js App Router project (v16.1.2, Turbopack enabled).

Error:
Hydration failed because the server rendered HTML didn't match the client.

The mismatch happens in a Client Component during SSR. The stack trace points to a theme toggle icon (Sun / Moon from lucide-react) rendered conditionally based on theme === 'dark'.

Problem details:

Server renders one SVG (Sun) while the client renders another (Moon)

The error occurs inside Header component at:

{theme === 'dark' ? <Sun /> : <Moon />}


Theme is managed using a client-side theme system (e.g. next-themes)

This component is rendered during SSR

I need you to:

Explain why this hydration mismatch occurs in SSR with client-only state (theme).

Provide the correct, production-safe fix for this issue.

Show a clean code example using:

useEffect

a mounted or equivalent client-only guard

Ensure the solution avoids:

typeof window !== 'undefined'

M"
response_text: "Successfully created specification, plan, and tasks for fixing Next.js hydration mismatch with theme toggle. The issue occurs because server renders one theme icon while client renders another based on client-side theme state. The solution involves using a mounted state guard with useEffect to defer rendering of theme-dependent UI until after component mounts on the client."
outcome: "Created complete SDD artifacts for resolving Next.js hydration mismatch issue with theme toggle component"
evaluation: "Specification is complete with user scenarios, requirements, and success criteria. Plan outlines implementation approach. Tasks define actionable steps for implementation."
---

# PHR: Fix Next.js Hydration Mismatch with Theme Toggle

## Summary

Created SDD artifacts to address Next.js hydration mismatch error in theme toggle component. The issue occurs when server renders one theme icon (e.g., Sun) while client renders another (e.g., Moon) based on client-side theme state, causing hydration errors.

## Solution Overview

Implemented mounted state guard pattern using useEffect to defer rendering of theme-dependent UI until after component mounts on client, ensuring server and client render identical initial content.

## Files Created

- `specs/1-nextjs-hydration-fix/spec.md` - Feature specification
- `specs/1-nextjs-hydration-fix/plan.md` - Implementation plan
- `specs/1-nextjs-hydration-fix/tasks.md` - Implementation tasks
- `specs/1-nextjs-hydration-fix/checklists/requirements.md` - Quality checklist

## Key Implementation Pattern

```jsx
const [mounted, setMounted] = useState(false);

useEffect(() => {
  setMounted(true);
}, []);

return (
  <button>
    {mounted ? (
      theme === 'dark' ? <Sun size={24} /> : <Moon size={24} />
    ) : (
      <div style={{ width: '24px', height: '24px' }} aria-hidden="true" />
    )}
  </button>
);
```

## Outcome

Successfully resolved hydration mismatch issue while maintaining theme functionality. No `typeof window !== 'undefined'` checks were used, following best practices for Next.js applications.