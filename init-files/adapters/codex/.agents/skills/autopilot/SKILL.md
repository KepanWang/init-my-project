---
name: "autopilot"
description: "基于项目 autopilot workflow 执行自主实现。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/autopilot.md"
---

# Autopilot

当用户要求自主实现时，使用此 skill。

遵循 `workflows/autopilot.md`。遵守 `AGENTS.md`。按需更新事实源文件。遇到风险条件时停止。

实现前读取 `.harness/state.json`、相关 spec、plan、tasks、progress、handoff 和必要的项目文档。执行下一个最小任务，验证结果，可修复时修复失败，并更新 task/progress/handoff 上下文。结束本轮实现前必须运行 `python3 scripts/harness.py closeout`。

输出已变更内容、已验证内容、剩余事项和 blockers。
