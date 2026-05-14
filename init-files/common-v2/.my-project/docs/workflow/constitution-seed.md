# Constitution Seed

用于初始化 `/speckit.constitution`。建议 prompt：

```text
/speckit.constitution Please initialize project principles based on .my-project/docs/workflow/constitution-seed.md.
```

## Principles

1. Source of truth first：先读 `AGENTS.md`、`.harness/state.json`、`.my-project/TASKS.jsonl`、`.my-project/SESSION_SUMMARY.md`；需要项目背景时再补读 `.my-project/PROJECT.md`、`.my-project/DECISIONS.md` 和 `.my-project/raw/*`；feature 以 `specs/<feature>/` 为准。
2. Discovery before spec：需求不清先 `/discovery`；accepted discovery 先落到 `.harness/intake/discovery.md`，再用 `/spec-prep` 生成给 `/speckit.specify` 的 prompt。
3. Small correct changes：优先小而正确，避免无依据抽象、重写和兼容层。
4. Validation is delivery：真实命令写入 `.my-project/PROJECT.md`、`.my-project/RUNBOOK.md`、`.my-project/scripts/validate.sh`；行为变更默认补最小回归验证。
5. Safety gates：密钥、破坏性操作、生产部署、不可逆迁移、凭证变更、产品歧义都需确认。
6. Autopilot stops：`/autopilot` 可执行 inspect -> implement -> validate -> document，但遇到高风险、重复失败、上下文变差必须停。
7. Handoff over chat：长会话、卡住、切阶段前用 `/session-check` 和 `/handoff`；只有真的需要时才生成 `handoff.md`，新 session 从文件恢复。
8. Learn deliberately：`/review` 找风险，`/qa` 验收，`/retro` 复盘，`/update-memory` 只提升长期有效的知识；不能安全分类的候选项先进入 `.harness/pending-review.md`。
