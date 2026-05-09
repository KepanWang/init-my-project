# Discovery Workflow

需求或项目上下文不清时使用。该流程默认 write-through，而不是只输出 draft。

## Read Set

- 最多读取：`AGENTS.md`、`.harness/state.json`、`PROJECT.md`、`DECISIONS.md`、`SESSION_SUMMARY.md`。

## 步骤

- 澄清目标、用户、结果、范围内、范围外、命令、技术栈、外部依赖、安全边界和 open questions。
- 把已接受事实写入 `.harness/intake/discovery.md` 的 `discovery-intake` 受控区块。
- 运行 `python3 scripts/harness.py ensure-discovery`，把 accepted discovery 同步到 `PROJECT.md` 和 `RUNBOOK.md`。
- 若 `Name`、`Purpose`、`Primary users`、`Outcome`、`In scope`、`Out of scope` 仍缺失，则停止并列出 blockers。
- 只有 accepted discovery 完成后，才进入 `/spec-prep` 或 `/speckit.specify`。

## 输出

- `.harness/intake/discovery.md` updated
- `PROJECT.md` and `RUNBOOK.md` synchronized
- Ready for spec: yes/no
- Missing fields or blockers: ...
