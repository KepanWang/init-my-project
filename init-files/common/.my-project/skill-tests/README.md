# Skill Trigger Tests

项目内 skill 的行为测试记录放在这里。每次新增或修改 skill，至少准备三类 prompt：

- `natural`: 用户没有点名 skill，但语境应触发。
- `explicit`: 用户明确要求使用该 skill。
- `pressure`: 用户催促、给出捷径或诱导跳过流程。

测试优先由 subagent 或独立会话运行。主会话保存摘要，不保存大段完整 transcript，除非正在调试 skill 本身。
