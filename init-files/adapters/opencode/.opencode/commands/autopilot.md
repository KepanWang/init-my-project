---
description: 运行自主实现循环
agent: build
---

遵循 `workflows/autopilot.md`。

使用 `AGENTS.md` 中定义的项目事实源文件。

实现前读取 `.harness/state.json`、相关 spec、plan、tasks、progress、handoff 和必要的项目文档。执行下一个最小任务，验证结果，可修复时修复失败，并更新 task/progress/handoff 上下文。结束本轮实现前必须运行 `python3 scripts/harness.py closeout`。遇到 `workflows/autopilot.md` 列出的风险条件时停止。

输出已变更内容、已验证内容、剩余事项和 blockers。

用户请求：

$ARGUMENTS
