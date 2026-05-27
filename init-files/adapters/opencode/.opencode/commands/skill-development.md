---
description: 创建、修改并测试项目内 skill
agent: plan
---

遵循 `.my-project/workflows/skill-development.md`。

先明确 skill 目的、触发语境、输入、输出和停止条件。补充 natural trigger、explicit request、pressure prompt 三类测试。测试优先交给 subagent 或独立会话，不把完整测试上下文留在主流程。

完成后输出 skill path、trigger prompts、baseline result、with-skill result 和 remaining risks。

用户请求：

$ARGUMENTS
