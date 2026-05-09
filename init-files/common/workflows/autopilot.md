# Autopilot Workflow

用于自主实现；不替代 `spec.md`、`plan.md`、`tasks.md`，只负责执行。

## 循环

1. 先读最小治理集：`AGENTS.md`、`.harness/state.json`、当前 `specs/<feature>/`、`TASKS.jsonl`，必要时再补读 `PROJECT.md` 或 `RUNBOOK.md`。
2. 选下一个最小任务。
3. 做最小正确改动。
4. 运行 `scripts/validate.sh` 或已记录命令。
5. 能修就修；不能修就记录 blocker。
6. 更新 `progress.md`、`handoff.md`、`TASKS.jsonl` 和 `SESSION_SUMMARY.md` 的相关状态。
7. 结束本轮实现前执行 `python3 scripts/harness.py closeout`，让 durable facts 和 gate 状态自动收尾。
8. 必要时运行 `/session-check`。

## 停止

- 新增依赖、修改认证/权限/API。
- 破坏性数据库操作、删除数据或 migration。
- 修改 secrets、production 部署、不可逆迁移。
- 超出 `spec.md`、需求不清、需要业务决策。
- 同一验证失败 3 次、上下文变差、测试无法运行且风险高。

## 输出

- changed、verified、remaining、blockers。
- 更新 `progress.md` / `handoff.md`；功能收尾时写 `final-report.md`。
- 若阻塞，指出需要澄清的文件或问题。
