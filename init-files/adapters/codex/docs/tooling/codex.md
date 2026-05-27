# Codex 使用说明

此说明随 `codex` / `codex-full` profile 导出。

## Core Model

- 操控框架：CEO/orchestrator 主会话 + 内建 subagents
- 法则框架：Harness
- 技能框架：Speckit

优先顺序始终是：先看 Harness，再决定调用哪个 Speckit skill，再决定派哪个 subagent。

若当前步骤属于 `specify / clarify / plan / tasks / analyze`，主会话必须显式调用对应 skill：`$speckit-specify`、`$speckit-clarify`、`$speckit-plan`、`$speckit-tasks`、`$speckit-analyze`。不要把这些阶段降级为普通的“做个 plan”或“列个 task list”。

主会话是 router/CEO，不是长上下文 worker；默认产物是派工、阶段判断、风险判断和 closeout。完整 `spec.md`、`plan.md`、`tasks.md` 或 Speckit 长步骤文件由对应 skill/subagent 读取。

Speckit 核心链路必须串行；`analyze` 未通过或仍有 CRITICAL/HIGH 时，不得进入 `$speckit-implement`。

## Core Shape

- 不导出外部 `run-worker.sh`、`run-cto-loop.sh` 这类 CLI 子进程脚本。
- 主会话默认扮演 CEO/orchestrator。
- `specs/<feature>/tasks.md` 是任务唯一 canonical source。
- `.my-project/TASKS.jsonl` 只保留 active window 派生活动工作集。
- 项目管理文件统一在 `.my-project/`。

## Recommended Flow

1. `$discovery`
2. `$goal-setting`（当需要持续目标时）
3. `$spec-prep`
4. `$speckit-specify`
5. `$speckit-clarify`
6. `$plan-prep`
7. `$speckit-plan`
8. `$speckit-tasks`
9. `$speckit-analyze`
10. `$autopilot`

## Role Docs

- `.my-project/docs/roles/orchestrator.md`
- `.my-project/docs/roles/ceo.md`
- `.my-project/docs/roles/product-manager.md`
- `.my-project/docs/roles/cto.md`
- `.my-project/docs/roles/customer-manager.md`
- `.my-project/docs/roles/planner.md`
- `.my-project/docs/roles/analyzer.md`
- `.my-project/docs/roles/engineer.md`
- `.my-project/docs/roles/tester.md`
- `.my-project/docs/roles/reviewer.md`

## Key Files

- `AGENTS.md`
- `.harness/state.json`
- `.my-project/PROJECT.md`
- `.my-project/goals/active.md`
- `.my-project/TASKS.jsonl`
- `.my-project/SESSION_SUMMARY.md`
- `.my-project/raw/README.md`

## Harness Notes

- accepted discovery 写入 `.harness/intake/discovery.md`
- active goal 写入 `.my-project/goals/active.md`；被替代或完成后归档到 `.my-project/goals/history.md`
- 人工验收反馈写入 `.harness/intake/review-feedback.md`
- 进入 implement 前，确保 `python3 .my-project/scripts/harness.py ensure-tasks` 可通过
- 结束一轮工作后，运行 `python3 .my-project/scripts/harness.py closeout`；无 current feature 时它执行 session closeout，有 current feature 时执行 feature closeout

## Skills

- `$autopilot`：主会话 orchestrator-first 自动推进
- `$using-harness`：轻量启动，确定目标、阶段、skill 与 subagent
- `$goal-setting`：定义、替换、完成或归档 active goal
- `$skill-development`：创建、修改和 subagent 测试项目内 skill
- `$review-qa`：review 与 QA，并同步反馈闭环
- `$session-handoff`：仅在需要时生成 handoff
- `$memory-update` / `$experience-capture`：沉淀 durable knowledge
- `$project-index`：读取或更新 `.my-project/raw/`

`$autopilot` 只负责调度循环；大范围实现、review、QA 或文档修订应交给对应角色并读取其返回摘要。
