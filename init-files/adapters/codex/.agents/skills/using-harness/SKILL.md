---
name: "using-harness"
description: "Use at the start of a project conversation, after compaction, or when unsure which project workflow/skill applies. Establishes the minimal read set, active goal check, Harness gates, and Speckit skill routing before action."
compatibility: "Project bootstrap skill"
metadata:
  author: "init-my-project"
  source: "AGENTS.md"
---

# Using Harness

Use this as the lightweight startup routine for project work.

## Startup Check

1. Read at most the minimal set: `AGENTS.md`, `.harness/state.json`, `.my-project/SESSION_SUMMARY.md`, and `.my-project/goals/active.md`.
2. If `.harness/state.json` names a `current_feature`, read only the relevant `spec.md`, `plan.md`, or `tasks.md` needed for the next step.
3. If an active goal exists and is not complete, keep work aligned to it. If the user is setting a new goal, use `$goal-setting`.
4. If the next phase is `specify / clarify / plan / tasks / analyze`, invoke the matching Speckit skill explicitly before delegating or acting.
5. If implementation has meaningful risk or multiple roles are useful, dispatch subagents rather than expanding the main session context.

## Role Posture

The main session acts as CEO/orchestrator: decide direction, select roles, assign context, enforce stop conditions, and close out. Product, architecture, engineering, testing, review, and customer-experience judgment should be delegated when the work is non-trivial.

## Output

- current goal
- current phase
- next skill or subagent
- stop conditions to watch
