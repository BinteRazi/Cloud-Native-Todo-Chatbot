# 🧠 Reusable Skills Architecture

## Skill Rule Reminder (from doc)

* 2–6 decision points
* Human + AI collaboration
* Reusable across projects

---

## ✅ Skill 1: `task-intent-parser`

### Why Skill?

* Har message mein repeat hota hai
* 5–6 decision points
* Consistency bohot important

### Purpose

Natural language → structured intent

---

### SKILL.md (Concept)

```md
---
name: "task-intent-parser"
description: "Parse user natural language into structured todo intents."
version: "1.0.0"
---

## When to Use
- User sends a chat message related to tasks
- Before invoking any MCP tool

## Process
1. Identify action (add/list/update/delete/complete)
2. Extract task reference (id, title, description)
3. Detect ambiguity
4. Decide if clarification is required
5. Produce structured intent object

## Output Format
{
  action: "add | list | update | delete | complete",
  task_id?: number,
  title?: string,
  description?: string,
  status_filter?: "all | pending | completed",
  needs_clarification: boolean
}

## Quality Criteria
- Action must be unambiguous
- Never guess task_id
- Ask clarification if confidence < 80%
```

---

## ✅ Skill 2: `confirmation-responder`

### Why Skill?

* Judges ne explicitly likha: **Always confirm actions**
* Language consistency matters

### Purpose

Friendly confirmation messages generate karna

---

### Examples

* "✅ Task **Buy groceries** added successfully!"
* "🗑️ Task **Call mom** has been deleted."

---

## ✅ Skill 3: `conversation-context-builder`

### Purpose

Stateless request ko **context-aware** banana

### Process

* DB se messages fetch
* Summarize relevant history
* Remove noise
* Build agent prompt context

### Reusability

✔️ Any stateless AI system
✔️ Any chatbot project