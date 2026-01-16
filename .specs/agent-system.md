# 🧠 Hackathon Phase 3 – Reusable Intelligence Design

## Big Picture (Judges ko kya dikhana hai)

Phase 3 ka goal **"AI-assisted" nahi**, balkay **AI-native system** banana hai:

* MCP tools = **capabilities**
* Skills = **reusable workflows**
* Subagents = **autonomous decision-makers**
* Stateless server = **scalable intelligence**

---

# 🧩 Agent Strategy for Phase 3

Hum **3 layers** banayenge:

```
User (ChatKit)
   ↓
Main Todo Agent (Orchestrator)
   ↓
Reusable Skills (Human-guided)
   ↓
Autonomous Subagents (Decision-making)
   ↓
MCP Tools (Database actions)
```

---

# 🤖 1. MAIN AGENT — `todo-orchestrator`

### Type

➡️ **Agent (Coordinator)**
(Not skill, not subagent)

### Responsibility

* User ke natural language ko samajhna
* Decide karna:
  * Skill use karni hai?
  * Subagent invoke karna hai?
  * Direct MCP tool call?

### Decision Points

✅ 8–10 (high complexity → full agent)

### Behavior

* Conversation context read kare
* Intent identify kare
* Correct **skill/subagent/tool** route kare

---

## Example

User:

> "Delete the meeting task"

Flow:

1. Orchestrator samjhay → task ambiguous
2. **task-clarifier subagent** call
3. User se confirm
4. MCP `delete_task` tool call