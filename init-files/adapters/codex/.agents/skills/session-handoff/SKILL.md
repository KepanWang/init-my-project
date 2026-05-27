---
name: "session-handoff"
description: "评估 session 健康度，并在需要时生成清晰 handoff。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/session-check.md + workflows/handoff.md"
---

# Session Handoff

当工作应切换到新 session，或当前上下文开始变陈旧时，使用此 skill。

遵循 `.my-project/workflows/session-check.md` 和 `.my-project/workflows/handoff.md`。新 session 应从 source files 恢复，而不是依赖聊天历史。

先给出一个 session-check 类别：`continue`、`handoff-recommended`、`handoff-required` 或 `blocked`。如果需要 handoff，则记录当前目标、source files、已完成工作、验证结果、已知问题、失败尝试、决策、用户指令、下一步、停止条件以及建议的新 session prompt。

只有在确实需要 handoff 时，才写入 `specs/<feature>/handoff.md`。否则更新 `.my-project/SESSION_SUMMARY.md`，并说明为何未创建 feature handoff。
