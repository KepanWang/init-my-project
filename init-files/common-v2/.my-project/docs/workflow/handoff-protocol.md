# Handoff 协议

以下情况建议 handoff：

- 对话大约达到 20-30 轮。
- 一个 milestone 已完成。
- 下一步是 review、QA、deploy 或 migration。
- 调试循环开始重复。
- 上下文被污染或互相矛盾。
- AI 重复询问已经回答过的问题。
- 工作从 discovery 阶段切换到 implementation 阶段。

feature 工作应通过 `specs/<feature>/handoff.md` 交接。项目级状态写入 `.my-project/SESSION_SUMMARY.md`。
