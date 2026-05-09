---
description: 在写 spec 前澄清模糊需求
agent: plan
---

遵循 `workflows/discovery.md`。

使用 `AGENTS.md` 中定义的项目事实源文件。

提问前，如文件存在，先读取 `PROJECT.md`、`DECISIONS.md`、`TASKS.jsonl` 和 `SESSION_SUMMARY.md`。用此命令澄清项目上下文、用户、workflows、技术约束、guardrails、里程碑和 acceptance criteria。除非用户明确要求保存 discovery 结果，否则不要修改文件。

按 `workflows/discovery.md` 中的章节输出 `Requirement Discovery Draft`，并在结尾说明该需求是否已可进入 `/spec-prep`。

用户请求：

$ARGUMENTS
