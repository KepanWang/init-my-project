---
name: "using-harness"
description: "Use at startup, after compaction, or when workflow routing is unclear. Establishes minimal read set, active goal, Harness gates, and Speckit routing."
compatibility: "Project bootstrap skill"
metadata:
  author: "init-my-project"
  source: "AGENTS.md"
---

# Using Harness

Use this as the lightweight startup routine for project work.

## Startup Check

1. Read only `AGENTS.md`, `.harness/state.json`, `.my-project/SESSION_SUMMARY.md`, and `.my-project/goals/active.md`.
2. For a `current_feature`, read paths, status, `TASKS.jsonl` active window, and only the smallest needed `spec/plan/tasks` fragment.
3. Keep work aligned to active goal; use `$goal-setting` when it changes.
4. For `specify / clarify / plan / tasks / analyze`, invoke the matching Speckit skill.
5. For full artifacts, long Speckit procedures, implementation, review, or QA, dispatch a subagent.

## Role Posture

The main session is CEO/orchestrator: decide direction, roles, context, stop conditions, and closeout. Delegate non-trivial product, architecture, engineering, testing, review, and customer-experience work.

Delegation input: target, paths, allowed read scope, output contract. Main session consumes summary, blockers, and evidence.

## Output

- current goal
- current phase
- next skill or subagent
- stop conditions to watch
