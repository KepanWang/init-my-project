---
name: "review-qa"
description: "Run project review and acceptance testing workflows."
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/review.md + workflows/qa.md"
---

# Review QA

Use this skill for review and acceptance testing.

Follow `workflows/review.md` for code review and `workflows/qa.md` for acceptance testing. Findings and untested areas are the primary output.

For review, check requirements alignment, architecture fit, small-change discipline, error handling, tests, security, secrets, docs, migration risk, and deployment risk. Output findings first by severity with file/line references when possible.

For QA, verify acceptance criteria, user scenarios, edge cases, regressions, documented commands, and unsupported areas. Output scope, criteria results, test results, issues found, not-tested areas, and release readiness.
