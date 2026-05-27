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

遵循 `.my-project/workflows/discovery.md`。遵守 `AGENTS.md`。该 skill 默认 write-through。

如文件存在，读取 `.harness/state.json`、`.my-project/PROJECT.md`、`.my-project/DECISIONS.md`、`.my-project/TASKS.jsonl` 和 `.my-project/SESSION_SUMMARY.md`。需要快速理解结构时，再补读 `.my-project/raw/README.md`。澄清项目上下文、用户、workflows、技术约束、guardrails、里程碑和 acceptance criteria。

把 accepted discovery 写入 `.harness/intake/discovery.md`，运行 `python3 .my-project/scripts/harness.py ensure-discovery`，并说明是否已可进入 spec preparation。
