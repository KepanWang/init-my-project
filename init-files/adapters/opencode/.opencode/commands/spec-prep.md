---
description: 把 discovery 输出整理成干净的 spec prompt
agent: plan
---

遵循 `.my-project/workflows/spec-prep.md`。

只使用最终决策，明确保留 open questions。

优先读取 `.harness/intake/discovery.md`、`.my-project/PROJECT.md` 和用户提供的需求。删除 brainstorming、重复讨论和未解决备选方案。保留已确认的决策、requirements、business rules、non-goals、acceptance criteria 和 open questions。

输出适用于 `/speckit.specify` 或等效 specification 流程的 `Spec Prompt`。

用户请求：

$ARGUMENTS
