---
description: "Ensure accepted discovery is synchronized before specification"
---

Make sure accepted discovery facts are written into `.harness/intake/discovery.md`, then run `python3 .my-project/scripts/harness.py ensure-discovery`.

If required discovery fields are still missing, stop and report the blockers instead of continuing to `/speckit.specify`.
