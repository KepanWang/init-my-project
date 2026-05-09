# Harness Workflow 扩展

为 Spec Kit 提供项目级 state sync、治理门禁和自动 closeout。

## Hooks

- `after_constitution`: 初始化 `.harness/state.json` 与 managed blocks
- `before_specify`: 确保 accepted discovery 已同步
- `after_specify` / `after_clarify`: 同步当前 feature 和 open questions
- `before_plan`: 校验 spec readiness
- `after_plan`: 同步技术上下文和验证策略
- `before_tasks`: 校验 plan readiness
- `after_tasks`: 同步 active queue 到 `TASKS.jsonl`
- `before_implement`: 校验 implement readiness
- `after_implement`: 自动 closeout

## Runtime

该扩展依赖 `python3 scripts/harness.py`。如果目标项目没有 Python 3，gate 会明确失败。
