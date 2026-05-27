---
description: "Run automatic closeout after implementation"
---

Before running the script, update any new durable decision, runbook note, lesson, `progress.md`, and `.my-project/SESSION_SUMMARY.md` details discovered during this implementation loop.

If session-check indicates a real handoff is needed, update `handoff.md` first. Otherwise do not create one just for routine closeout.

Then run `python3 .my-project/scripts/harness.py closeout`. It automatically runs session closeout when no current feature exists, and feature closeout when `.harness/state.json.current_feature` is set.
