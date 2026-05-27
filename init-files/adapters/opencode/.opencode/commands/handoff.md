---
description: 创建或更新 feature handoff
agent: build
---

遵循 `.my-project/workflows/handoff.md`。

存在 feature 上下文时，写入或更新 `specs/<feature>/handoff.md`。

记录当前目标、事实源文件、已完成工作、进行中工作、验证结果、已知问题、失败尝试、决策、用户指令、建议下一步、停止条件以及建议的新 session prompt。

如果不存在 feature 上下文，则改为更新 `.my-project/SESSION_SUMMARY.md`，并说明为何未创建 feature handoff。

用户请求：

$ARGUMENTS
