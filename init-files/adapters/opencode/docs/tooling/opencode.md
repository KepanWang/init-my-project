# OpenCode Usage

此说明只会随 `opencode` / `opencode-full` profile 导出。

## 入口

- OpenCode 项目 workflow 使用 `.opencode/commands/*.md`。
- Vendored Spec Kit 命令使用 `.opencode/command/*.md`。
- Harness hooks 通过 `.specify/extensions.yml` 自动运行。

## 推荐顺序

1. `/speckit.constitution`
2. `/discovery`
3. `/goal-setting`（当需要持续目标时）
4. `/spec-prep`
5. `/speckit.specify`
6. `/speckit.clarify`
7. `/plan-prep`
8. `/speckit.plan`
9. `/speckit.tasks`
10. `/speckit.analyze`
11. `/autopilot`

Spec Kit 核心链路必须串行；`/speckit.analyze` 未通过时，不得进入 implement。若 analyze 返回 CRITICAL/HIGH，先修正 spec/plan/tasks，再重新运行 tasks sync 和 analyze。

## Harness 约定

- `discovery` 是 write-through：accepted discovery 必须落到 `.harness/intake/discovery.md`。
- active goal 写入 `.my-project/goals/active.md`，历史目标写入 `.my-project/goals/history.md`。
- `.my-project/PROJECT.md`、`.my-project/RUNBOOK.md`、`.my-project/SESSION_SUMMARY.md` 的 `HARNESS` 区块由 hook 和 `python3 .my-project/scripts/harness.py` 维护。
- 进入 implement 前，确保 `./.my-project/scripts/validate.sh` 已是项目真实验证入口。
- 如 gate 失败，先看 `.harness/state.json`、`.my-project/PROJECT.md`、`.my-project/SESSION_SUMMARY.md`。

## 深度命令

- `/review`、`/qa`、`/retro`、`/update-memory` 仍可手动使用。
- `update-memory` 只用于 closeout 后仍未自动归档的 durable facts。
