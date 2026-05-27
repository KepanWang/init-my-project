---
description: 运行自主实现循环
agent: build
---

遵循 `.my-project/workflows/autopilot.md`。

使用 `AGENTS.md` 中定义的项目事实源文件。

实现前读取 `.harness/state.json`、`.my-project/goals/active.md`、`.my-project/TASKS.jsonl` active window 和必要项目索引。完整 spec、plan、tasks、progress、handoff 由对应 command/agent 在执行范围内读取。Speckit 核心阶段必须串行，尤其不得并行启动 plan/tasks/analyze/implement；analyze 未 passed 时不得 implement。执行下一个最小任务，验证结果，可修复时修复失败，并更新 task/progress/handoff 上下文。复杂实现后先做 review，再做 QA。结束本轮工作前必须运行 `python3 .my-project/scripts/harness.py closeout`，由它自动选择 session closeout 或 feature closeout。遇到 `.my-project/workflows/autopilot.md` 列出的风险条件时停止。

输出已变更内容、review 结论、已验证内容、剩余事项和 blockers。

用户请求：

$ARGUMENTS
