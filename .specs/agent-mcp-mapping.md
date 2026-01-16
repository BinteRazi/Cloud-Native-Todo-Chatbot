# 🔗 Agent + MCP Tool Mapping

## Integration Strategy

| Situation        | Who Handles                      | Trigger Condition |
| ---------------- | -------------------------------- | ----------------- |
| Intent detection | `task-intent-parser` (Skill)     | User sends message |
| Ambiguous task   | `task-clarifier` (Subagent)      | Confidence < 80% |
| DB operation     | MCP Tool                         | Structured intent received |
| Error response   | `tool-error-handler` (Subagent)  | MCP tool returns error |
| Friendly reply   | `confirmation-responder` (Skill) | Operation completed |
| Context building | `conversation-context-builder` (Skill) | New conversation |

## Flow Diagram

```
User Message
    ↓
[task-intent-parser skill]
    ↓
Intent Structured → Check Ambiguity
    ↓ Yes                    ↓ No
[task-clarifier] ←→ Proceed to MCP
    ↓                        ↓
User Confirmation      [MCP Tool Call]
    ↓                        ↓
[tool-error-handler] ←→ Success/Error Check
    ↓                        ↓
Response Built ←→ [confirmation-responder skill]
    ↓
User Response
```

## Decision Matrix

### When to Use Each Component:

**Skills (Human-guided, 2-6 decisions):**
- task-intent-parser: Always first
- confirmation-responder: Always last
- conversation-context-builder: At start of each session

**Subagents (Autonomous, 7+ decisions):**
- task-clarifier: When ambiguity detected
- tool-error-handler: When MCP error occurs
- conversation-resumer: When resuming previous session

**MCP Tools:**
- Direct invocation after skill processing
- Error handling delegated to subagent