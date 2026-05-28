# Harness Migration

Harness 把 bootstrap 从“建议型 scaffold”收敛为“少量 canonical 文档 + `.harness/state.json` + hook 驱动门禁”。

## 新项目

- 直接重新导出新 profile。
- 默认导出使用 `codex`。
- OpenCode 使用 `opencode` / `opencode-full`。
- Codex full 变体使用 `codex-full`。

## 旧项目审计

运行：

```bash
./scripts/audit-bootstrap-drift.sh /path/to/project
```

重点检查：

- 是否已有 `.harness/state.json`、`.harness/intake/discovery.md`、`.harness/intake/review-feedback.md`、`.harness/pending-review.md`
- 是否仍保留旧的 `memory-bank/projectbrief.md`、`product-context.md`、`active-context.md`、`tech-context.md`、`decision-log.md`
- `.my-project/scripts/validate-governance.sh` 与 `.my-project/scripts/harness.py` 是否存在
- `.my-project/docs/tooling/` 中是否只保留当前 profile 对应的一份指南

## 手工迁移建议

1. 先备份旧项目的 memory 文档。
2. 把长期项目/产品/技术事实合并进 `.my-project/PROJECT.md`。
3. 把 accepted discovery 写入 `.harness/intake/discovery.md`。
4. 运行 `python3 .my-project/scripts/harness.py init` 和 `python3 .my-project/scripts/harness.py ensure-discovery`。
5. 删除旧的冗余 memory 文件，只保留 `.my-project/memory/lessons-learned.md`。
6. 将验证入口统一到 `./.my-project/scripts/validate.sh`，并确保它会调用 `./.my-project/scripts/validate-governance.sh`。

## 注意

- `AGENTS.md` 不会自动迁移或自动改写。
- 首版迁移说明只提供审计与手动步骤，不会自动重写旧项目。
