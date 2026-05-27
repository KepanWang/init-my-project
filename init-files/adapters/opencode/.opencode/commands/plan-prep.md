---
description: 从 spec.md 准备技术规划 prompt
agent: plan
---

遵循 `.my-project/workflows/plan-prep.md`。

读取当前 feature 的 `spec.md`，以及相关 `.my-project/PROJECT.md`、`.my-project/DECISIONS.md`、`.my-project/RUNBOOK.md` 和现有约束。在不写代码的前提下总结实现需求。

输出 `Plan Prep Draft` 和建议的 `/speckit.plan` prompt。

用户请求：

$ARGUMENTS
