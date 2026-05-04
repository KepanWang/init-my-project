---
name: "autopilot"
description: "Execute autonomous implementation using the project autopilot workflow."
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/autopilot.md"
---

# Autopilot

Use this skill when the user asks for autonomous implementation.

Follow `workflows/autopilot.md`. Respect `AGENTS.md`. Update source-of-truth files as required. Stop on risk conditions.

Read relevant spec, plan, tasks, progress, handoff, and project memory files before implementation. Execute the next small task, validate it, fix failures when feasible, and update task/progress/handoff context.

Output what changed, what was verified, what remains, and any blockers.
