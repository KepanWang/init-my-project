---
name: "goal-setting"
description: "Use when starting a project, replacing or completing a long-running objective, or when the user asks to define, track, set, update, finish, cancel, or resume a goal. Guides a complete goal record and optional Codex goal integration."
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/goal-setting.md"
---

# Goal Setting

Use this skill to turn intent into an active goal that can guide multiple turns.

Follow `.my-project/workflows/goal-setting.md`.

Confirm:

- desired outcome
- done criteria
- scope and out of scope
- constraints
- verification method
- whether an existing active goal should continue, complete, cancel, or be replaced

Write the accepted goal to `.my-project/goals/active.md`. If replacing an old goal, append the old record to `.my-project/goals/history.md`.

Use Codex goal tools only when the user explicitly asks to set or track a goal in the current conversation. The document record remains the durable project source.

Output the active goal, done criteria, verification, and next workflow step.
