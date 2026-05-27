---
name: "autopilot"
description: "基于项目 autopilot workflow 执行自主实现。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/autopilot.md"
---

# Autopilot

当用户要求自动推进时，使用此 skill。

遵循 `.my-project/workflows/autopilot.md`。遵守 `AGENTS.md`。该 skill 的默认心智是 orchestrator-first，而不是单会话吃完整个任务面。

先读取 `.harness/state.json`、`.my-project/goals/active.md`、`.my-project/TASKS.jsonl` active window 和必要的项目索引。主会话负责判断阶段、分流 `patch` / `spec-change`、指定必读路径与读取范围；完整 `spec / plan / tasks` 和大范围 artifact 由被调度的 product-manager、cto、customer-manager、planner、analyzer、engineer、tester、reviewer 读取。

凡下一步属于 `specify / clarify / plan / tasks / analyze` 阶段，必须显式调用 `$speckit-specify`、`$speckit-clarify`、`$speckit-plan`、`$speckit-tasks` 或 `$speckit-analyze`；不要把这些阶段简化成普通的 plan 或 task list。

核心阶段必须串行，不得同时派发 plan/tasks/analyze/implement。若 analyze blocked，先派 planner/相关角色修正，再重新 analyze；只有 passed 才能 implement。

结束本轮实现前必须运行 `python3 .my-project/scripts/harness.py closeout`。

复杂实现完成后先安排 reviewer 做需求一致性和代码质量审查，再安排 tester 复验。结束本轮工作前运行 `python3 .my-project/scripts/harness.py closeout`，由它自动选择 session closeout 或 feature closeout。输出已变更内容、review 结论、已验证内容、剩余事项和 blockers。
