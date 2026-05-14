# Harness Workflow 扩展

为 Spec Kit 提供项目级 state sync、治理门禁和自动 closeout。

## Hooks

- `after_constitution`: 初始化 `.harness/state.json` 与 managed blocks
- `before_specify`: 确保 accepted discovery 已同步
- `after_specify` / `after_clarify`: 同步当前 feature 和 open questions
- `before_plan`: 校验 spec readiness
- `after_plan`: 同步技术上下文和验证策略
- `before_tasks`: 校验 plan readiness
- `after_tasks`: 同步 active queue 到 `.my-project/TASKS.jsonl`
- `after_analyze`: 同步 analyze 结果，并决定是否允许进入 implement
- `before_implement`: 校验 analyze、task freshness、active queue 与验证入口
- `after_implement`: 自动 closeout

## Runtime

该扩展依赖 `python3 .my-project/scripts/harness.py`。如果目标项目没有 Python 3，gate 会明确失败。  
人工验收反馈和 promotion staging 通过 `.harness/intake/review-feedback.md` 与 `.harness/pending-review.md` 进入 closeout 闭环。
