# 事实源

冲突时按以下优先级：

1. 用户当前指令。
2. 当前 active goal。
3. 当前 feature 的 `spec.md`。
4. 当前 feature 的 `plan.md`。
5. 当前 feature 的 `tasks.md`。
6. 当前 feature 的 `progress.md` / `handoff.md`。
7. `.specify/memory/constitution.md`。
8. `AGENTS.md`。
9. `.harness/state.json`。
10. `.my-project/PROJECT.md` / `.my-project/DECISIONS.md` / `.my-project/TASKS.jsonl` / `.my-project/SESSION_SUMMARY.md`。
11. `.my-project/RUNBOOK.md`。
12. `.my-project/raw/*`。
13. `.my-project/memory/lessons-learned.md`。
14. 工具命令/skill。

此优先级只用于冲突裁决，不代表每次全量读取；默认最多读取 5 个治理工件。

discovery draft 只有写入 `.harness/intake/discovery.md` 并通过 harness sync 后才算 durable。

goal draft 只有写入 `.my-project/goals/active.md` 后才算 durable；若同步使用 Codex goal 能力，也必须保留文档记录。

`.my-project/docs/workflow/constitution-seed.md` 是 `/speckit.constitution` 默认输入；生成后的 `.specify/` 由 Spec Kit 维护。

`specs/<feature>/tasks.md` 是任务唯一 canonical source。`.my-project/TASKS.jsonl` 是 Harness 派生活动工作集，默认只保留当前 feature 的活动任务视图。
