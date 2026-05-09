---
name: "discovery"
description: "在写 spec 前澄清模糊需求。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/discovery.md"
---

# Discovery

当用户的需求较模糊，且在 specification 前需要先澄清时，使用此 skill。

遵循 `workflows/discovery.md`。遵守 `AGENTS.md`。除非明确要求，否则不要修改项目文件。

如文件存在，读取 `PROJECT.md`、`DECISIONS.md`、`TASKS.jsonl` 和 `SESSION_SUMMARY.md`。澄清项目上下文、用户、workflows、技术约束、guardrails、里程碑和 acceptance criteria。

输出 `Requirement Discovery Draft`，并说明是否已可进入 spec preparation。
