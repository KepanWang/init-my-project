---
description: 在写 spec 前澄清模糊需求
agent: plan
---

遵循 `.my-project/workflows/discovery.md`。

使用 `AGENTS.md` 中定义的项目事实源文件。

提问前，如文件存在，先读取 `.harness/state.json`、`.my-project/PROJECT.md`、`.my-project/DECISIONS.md`、`.my-project/TASKS.jsonl` 和 `.my-project/SESSION_SUMMARY.md`。用此命令澄清项目上下文、用户、workflows、技术约束、guardrails、里程碑和 acceptance criteria。把 accepted discovery 直接写入 `.harness/intake/discovery.md`，然后运行 `python3 .my-project/scripts/harness.py ensure-discovery`。

按 `.my-project/workflows/discovery.md` 输出结果，并在结尾说明该需求是否已可进入 `/spec-prep`。

用户请求：

$ARGUMENTS
