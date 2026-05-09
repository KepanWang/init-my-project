# Codex Usage

此说明只会随 `codex` / `codex-full` profile 导出。`init-my-project` 的默认 profile 仍是 `opencode`，所以在 Codex 环境中必须显式选择 `codex` 或 `codex-full`。

## 核心约定

- 在 Codex 里，`speckit-*` 是 skills，不是 OpenCode 风格的 `.opencode/command` slash 文件。
- Harness hooks 通过 `.specify/extensions.yml` 自动运行。
- 如 gate 失败，先看 `.harness/state.json`、`PROJECT.md`、`SESSION_SUMMARY.md`。

## Codex App

- 可以通过 slash 列表找到已启用 skills。
- 更稳的方式是直接使用 `$skill`，例如：
  - `$discovery`
  - `$spec-prep`
  - `$speckit-specify`
  - `$speckit-clarify`
  - `$plan-prep`
  - `$speckit-plan`
  - `$speckit-tasks`
  - `$autopilot`

## Codex CLI

- 以显式 skill 名称触发为主，例如：`Use speckit-plan on the current feature.`
- 推荐阶段顺序与 App 相同：`discovery -> spec-prep -> speckit-specify -> speckit-clarify -> plan-prep -> speckit-plan -> speckit-tasks -> autopilot`。

## Harness 约定

- `discovery` 是 write-through：accepted discovery 必须落到 `.harness/intake/discovery.md`。
- `PROJECT.md`、`RUNBOOK.md`、`SESSION_SUMMARY.md` 的 `HARNESS` 区块由 hook 和 `python3 scripts/harness.py` 维护。
- 进入 implement 前，确保 `./scripts/validate.sh` 已是项目真实验证入口。
- `review-qa`、`session-handoff`、`memory-update` 仍可作为深度人工补充流程使用。
