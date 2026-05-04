---
name: "session-handoff"
description: "Assess session health and capture a clean handoff when needed."
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/session-check.md + workflows/handoff.md"
---

# Session Handoff

Use this skill when work should move to a new session or context is getting stale.

Follow `workflows/session-check.md` and `workflows/handoff.md`. New sessions should resume from source files, not chat history.

First report one session-check category: `continue`, `handoff-recommended`, `handoff-required`, or `blocked`. If a handoff is needed, capture current objective, source files, completed work, validation, known issues, failed attempts, decisions, user instructions, next step, stop conditions, and a suggested new-session prompt.

Write `specs/<feature>/handoff.md` when feature context exists. Otherwise update `SESSION_SUMMARY.md` and explain why no feature handoff was created.
