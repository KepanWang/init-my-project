# Source Of Truth

冲突时按以下优先级：

1. 用户当前指令。
2. 当前 feature 的 `spec.md`。
3. 当前 feature 的 `plan.md`。
4. 当前 feature 的 `tasks.md`。
5. 当前 feature 的 `progress.md` / `handoff.md`。
6. `.specify/memory/constitution.md`。
7. `AGENTS.md`。
8. `PROJECT.md` / `DECISIONS.md` / `TASKS.jsonl` / `SESSION_SUMMARY.md`。
9. `memory-bank/`。
10. 工具命令/skill。

此优先级只用于冲突裁决，不代表每次全量读取；按当前任务渐进读取。

Discovery drafts 不是最终需求；只有被用户接受或转成 spec 后才生效。

`docs/workflow/constitution-seed.md` 是 `/speckit.constitution` 默认输入；生成后的 `.specify/` 由 Spec Kit 维护。

`TASKS.jsonl` 状态：`todo`、`in_progress`、`blocked`、`done`、`cancelled`。
