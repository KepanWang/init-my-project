# 项目经验 Skill

当一轮调研、排障、实现或复盘产出了可重复复用的项目经验时，不要只把它留在聊天记录里。

## 什么时候应该提升为 skill

- 这是一个以后还会重复遇到的坑。
- 这次总结出了一套固定步骤、命令序列或检查清单。
- 经验明显带有项目特性，既不适合塞进 `AGENTS.md`，又不能只靠一条 lesson 支撑下次执行。
- 你希望未来的 agent 在类似任务里直接触发这份经验。

## 什么时候不要提升

- 只是一次性结论或临时备注。
- 经验还没验证过。
- 与已有 skill 高度重复，只需要补充几行到现有 skill。

## 放在哪里

- 使用当前工具原生的项目内 skill 目录。
- 对 Codex 项目，默认放到 `.agents/skills/<skill-slug>/SKILL.md`。

## 最小写法

建议每个经验 skill 至少写清楚：

- 适用场景
- 何时使用
- 开始前先读
- 执行步骤
- 项目特例或禁忌
- 完成后同步

## 同步规则

- `.my-project/memory/lessons-learned.md` 留一句摘要和 skill 路径。
- `.my-project/SESSION_SUMMARY.md` 记录本轮新建或更新了哪个 skill。
- 若经验已经上升为稳定设计或运维知识，也同步更新 `.my-project/DECISIONS.md` 或 `.my-project/RUNBOOK.md`。
- skill 的新增或修改需要至少设计触发测试；优先由 subagent 跑 natural、explicit、pressure 三类 prompt。
- 不要把项目专属经验、个人偏好或一次性 workflow 直接提升进 common 模板。
