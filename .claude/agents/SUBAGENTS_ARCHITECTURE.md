# 🧠 Autonomous Subagents Architecture

Doc ke mutabiq:

> **7+ decisions → Subagent**

---

## 🤖 Subagent 1: `task-clarifier`

### Problem it Solves

User bolta hai:

> "Delete the meeting task"

But:

* Multiple "meeting" tasks ho sakti hain

---

### Role Definition

```
Name: task-clarifier
Autonomy Level: High
Invocation: Automatic when ambiguity detected
```

### Decision Authority

**Can Decide**

* Task ambiguous hai ya nahi
* Clarification ka question kya ho

**Must Escalate**

* Agar user response unclear ho

---

### Output Format

```
=== TASK CLARIFICATION ===
Issue: Multiple matching tasks found
Candidates:
- Task 2: "Team meeting"
- Task 7: "Client meeting"
Question: Which task would you like to delete?
```

---

## 🤖 Subagent 2: `tool-error-handler`

### Why?

Judges ne bola:

> "Handle errors gracefully"

Error handling **autonomous** honi chahiye.

---

### Responsibilities

* MCP tool error analyze kare
* User-friendly message banaye
* Retry / alternate action suggest kare

---

### Example

MCP Error:

```
Task not found
```

Subagent Response:

```
❌ I couldn't find that task.
Would you like to:
1️⃣ See all tasks?
2️⃣ Try another task ID?
```

---

## 🤖 Subagent 3: `conversation-resumer`

### Why?

Requirement:

> "Resume conversations after server restart"

---

### Decisions

* Previous intent incomplete?
* User continuing old task?
* New conversation start?

---

### Example

User:

> "Yes, delete it"

Subagent:

* Checks last pending clarification
* Continues previous flow