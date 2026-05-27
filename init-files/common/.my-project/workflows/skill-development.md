# Skill Development Workflow

用于创建、修改和验证项目内 skill。

## 原则

- skill 是会影响 agent 行为的代码化文档，不是普通说明。
- 先定义触发场景，再写 skill，再验证触发。
- 测试优先交给 subagent 或独立会话，避免主会话长期持有测试上下文。

## 步骤

1. 明确 skill 目的、触发语境、输入、输出和停止条件。
2. 编写 2-3 个真实 prompt：自然触发、显式请求、压力场景，并登记到 `.my-project/skill-tests/trigger-prompts.json`。
3. 让 subagent 跑 baseline：不加载新 skill 或加载旧 skill，记录失败模式。
4. 编写或修改 `.agents/skills/<skill>/SKILL.md`。
5. 让 subagent 跑 with-skill 测试，检查是否被正确触发、是否过早行动、是否遵守输出契约。
6. 若失败，记录 rationalization 并收紧 description 或正文规则。
7. 把测试 prompt、观察结果和结论写入 `.my-project/skill-tests/`、skill 附近的 `tests/` 或 `.my-project/SESSION_SUMMARY.md`。

## 输出

- skill path
- trigger prompts
- baseline result
- with-skill result
- remaining risks
