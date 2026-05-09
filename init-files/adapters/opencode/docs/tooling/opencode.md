# OpenCode Usage

此说明只会随 `opencode` / `opencode-full` profile 导出。

## 入口

- OpenCode 项目 workflow 使用 `.opencode/commands/*.md`。
- Vendored Spec Kit 命令使用 `.opencode/command/*.md`。
- Harness hooks 通过 `.specify/extensions.yml` 自动运行。

## 推荐顺序

1. `/speckit.constitution`
2. `/discovery`
3. `/spec-prep`
4. `/speckit.specify`
5. `/speckit.clarify`
6. `/plan-prep`
7. `/speckit.plan`
8. `/speckit.tasks`
9. `/autopilot`

## Harness 约定

- `discovery` 是 write-through：accepted discovery 必须落到 `.harness/intake/discovery.md`。
- `PROJECT.md`、`RUNBOOK.md`、`SESSION_SUMMARY.md` 的 `HARNESS` 区块由 hook 和 `python3 scripts/harness.py` 维护。
- 进入 implement 前，确保 `./scripts/validate.sh` 已是项目真实验证入口。
- 如 gate 失败，先看 `.harness/state.json`、`PROJECT.md`、`SESSION_SUMMARY.md`。

## 深度命令

- `/review`、`/qa`、`/retro`、`/update-memory` 仍可手动使用。
- `update-memory` 只用于 closeout 后仍未自动归档的 durable facts。
