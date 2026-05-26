# Codex V2 使用说明

此说明只随 `codex --v2` / `codex-full --v2` 导出。

## Core Model

- 操控框架：主会话 + 内建 subagents
- 法则框架：Harness
- 技能框架：Speckit

优先顺序始终是：先看 Harness，再决定调用哪个 Speckit skill，再决定派哪个 subagent。

若当前步骤属于 `specify / clarify / plan / tasks / analyze`，主会话必须显式调用对应 skill：`$speckit-specify`、`$speckit-clarify`、`$speckit-plan`、`$speckit-tasks`、`$speckit-analyze`。不要把这些阶段降级为普通的“做个 plan”或“列个 task list”。

## What Changes In V2

- 不再导出 `run-worker.sh`、`run-cto-loop.sh` 这类外部 CLI 子进程脚本。
- 主会话默认扮演 orchestrator。
- `specs/<feature>/tasks.md` 是任务唯一 canonical source。
- `.my-project/TASKS.jsonl` 只是派生活动工作集。
- 项目管理文件统一在 `.my-project/`。

## Recommended Flow

1. `$discovery`
2. `$spec-prep`
3. `$speckit-specify`
4. `$speckit-clarify`
5. `$plan-prep`
6. `$speckit-plan`
7. `$speckit-tasks`
8. `$speckit-analyze`
9. `$autopilot`

## Role Docs

- `.my-project/docs/roles/orchestrator.md`
- `.my-project/docs/roles/planner.md`
- `.my-project/docs/roles/analyzer.md`
- `.my-project/docs/roles/implementer.md`
- `.my-project/docs/roles/tester.md`

## Key Files

- `AGENTS.md`
- `.harness/state.json`
- `.my-project/PROJECT.md`
- `.my-project/TASKS.jsonl`
- `.my-project/SESSION_SUMMARY.md`
- `.my-project/raw/README.md`

## Harness Notes

- accepted discovery 写入 `.harness/intake/discovery.md`
- 人工验收反馈写入 `.harness/intake/review-feedback.md`
- 进入 implement 前，确保 `python3 .my-project/scripts/harness.py ensure-tasks` 可通过
- 结束一轮实现后，运行 `python3 .my-project/scripts/harness.py closeout`

## Skills

- `$autopilot`：主会话 orchestrator-first 自动推进
- `$review-qa`：review 与 QA，并同步反馈闭环
- `$session-handoff`：仅在需要时生成 handoff
- `$memory-update` / `$experience-capture`：沉淀 durable knowledge
- `$project-index`：读取或更新 `.my-project/raw/`
