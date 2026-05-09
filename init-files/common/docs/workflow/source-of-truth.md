# 事实源

冲突时按以下优先级：

1. 用户当前指令。
2. 当前 feature 的 `spec.md`。
3. 当前 feature 的 `plan.md`。
4. 当前 feature 的 `tasks.md`。
5. 当前 feature 的 `progress.md` / `handoff.md`。
6. `.specify/memory/constitution.md`。
7. `AGENTS.md`。
8. `.harness/state.json`。
9. `PROJECT.md` / `DECISIONS.md` / `TASKS.jsonl` / `SESSION_SUMMARY.md`。
10. `RUNBOOK.md`。
11. `memory-bank/lessons-learned.md`。
12. 工具命令/skill。

此优先级只用于冲突裁决，不代表每次全量读取；默认最多读取 5 个治理工件。

discovery draft 只有写入 `.harness/intake/discovery.md` 并通过 harness sync 后才算 durable。

`docs/workflow/constitution-seed.md` 是 `/speckit.constitution` 默认输入；生成后的 `.specify/` 由 Spec Kit 维护。

`TASKS.jsonl` 状态：`todo`、`in_progress`、`blocked`、`done`、`cancelled`。
