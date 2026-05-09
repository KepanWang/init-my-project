# Update Memory Workflow

用于深度人工复盘；baseline closeout 已由 harness hooks 自动完成。

## 步骤

- 读取 retro、lessons、decisions、runbook、session summaries 和 `.harness/pending-review.md`。
- 只处理 auto-closeout 无法安全分类的 durable facts。
- 改高优先级规则文件前先提出建议；`AGENTS.md` 不接受自动提升。
- 不把一次性修复塞进 `AGENTS.md`。

## 提升逻辑

- 单 feature：`specs/<feature>/retrospective.md`。
- 跨 feature：`memory-bank/lessons-learned.md`。
- 稳定决策：`DECISIONS.md`。
- 运维步骤：`RUNBOOK.md`。
- 长期协作规则：proposal only，待人工确认后再写 `AGENTS.md`。
