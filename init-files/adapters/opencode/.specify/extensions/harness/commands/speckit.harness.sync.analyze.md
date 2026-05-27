---
description: "Synchronize analyze result and decide whether implementation may proceed"
---

Review the current analysis result.

- If there are unresolved CRITICAL / HIGH findings, run `python3 .my-project/scripts/harness.py sync-analyze --status blocked --summary "<one-line blocker summary>"` and stop before implementation.
- If analysis is clean enough to proceed, run `python3 .my-project/scripts/harness.py sync-analyze --status passed`.

Do not edit `tasks.md` inside analyze. If task changes are needed, return to the planner or user first, then re-run task sync.
