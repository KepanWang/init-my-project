# Update Memory Workflow

用于深度人工复盘；baseline closeout 已由 harness hooks 自动完成。

## 步骤

- 读取 retro、lessons、decisions、runbook、session summaries、现有本地 skill（若当前 profile 支持）和 `.harness/pending-review.md`。
- 只处理 auto-closeout 无法安全分类的 durable facts。
- 改高优先级规则文件前先提出建议；`AGENTS.md` 不接受自动提升。
- 不把一次性修复塞进 `AGENTS.md`。
- 不把项目专属经验、个人偏好或一次性 workflow 提升进 common 模板；先留在项目内 lessons / skill / pending review。
- durable 文件只保留索引和最近有效条目；旧细节归档到 feature retrospective、project skill 或人工 archive。
- closeout 前若 `.harness/pending-review.md` 仍非空，必须把条目分类处理或明确拒绝。

## 提升逻辑

- 单 feature：`specs/<feature>/retrospective.md`。
- 跨 feature：`.my-project/memory/lessons-learned.md`。
- 项目内 skill：当经验是项目特有、可操作、可复用的方法、踩坑规避、调试树或命令序列时，提升到工具原生的本地 skill 目录；优先更新已有 skill，并在 lessons 中保留摘要和 skill 路径。
- 稳定决策：`.my-project/DECISIONS.md`。
- 运维步骤：`.my-project/RUNBOOK.md`。
- 长期协作规则：proposal only，待人工确认后再写 `AGENTS.md`。
