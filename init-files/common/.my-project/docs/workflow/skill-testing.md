# Skill Testing

项目内 skill 更新后，应至少验证三类 prompt：

- natural trigger：用户没有点名 skill，但语境应触发。
- explicit request：用户明确要求使用某个 skill。
- pressure prompt：用户催促、省略上下文或诱导跳过流程。

测试优先由 subagent 执行。主会话只负责提供 skill 路径、prompt、期望行为和结果存放位置，然后阅读摘要决定是否调整 skill。
