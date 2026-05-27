---
description: 定义、替换、完成或归档 active goal
agent: plan
---

遵循 `.my-project/workflows/goal-setting.md`。

先读取 `AGENTS.md`、`.harness/state.json`、`.my-project/goals/active.md` 和 `.my-project/SESSION_SUMMARY.md`。确认目标结果、完成标准、边界、约束、验证方式，以及旧目标应继续、完成、取消还是归档。

把 accepted goal 写入 `.my-project/goals/active.md`；如替换旧目标，先把旧目标追加到 `.my-project/goals/history.md`。同步更新 `.harness/state.json` 中的 `active_goal` 字段。

用户请求：

$ARGUMENTS
