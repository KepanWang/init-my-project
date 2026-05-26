# Autopilot Workflow

用于自主实现；不替代 `spec.md`、`plan.md`、`tasks.md`，只负责在 Harness 规则下推进执行。

## 循环

1. 主会话先读最小治理集：`AGENTS.md`、`.harness/state.json`、当前 `specs/<feature>/`、`.my-project/TASKS.jsonl`，必要时再补读 `.my-project/raw/README.md`、`.my-project/PROJECT.md` 或 `.my-project/RUNBOOK.md`。
2. 主会话只负责判断阶段、挑选最小任务、指定必读上下文，并按需调度 planner、analyzer、implementer、tester。
3. 若下一步属于 `specify / clarify / plan / tasks / analyze` 阶段，必须显式调用 `$speckit-specify`、`$speckit-clarify`、`$speckit-plan`、`$speckit-tasks` 或 `$speckit-analyze`，不要用普通 planning 或临时 task list 替代。
4. 若当前是 patch，直接执行最小改动；若当前是 spec-change，先确保 `delta_scope` 已写入 `.harness/state.json`。
5. 运行 `./.my-project/scripts/validate.sh` 或已记录命令。
6. 能修就修；不能修就记录 blocker。
7. 更新 `progress.md`、`.my-project/TASKS.jsonl` 和 `.my-project/SESSION_SUMMARY.md` 的相关状态；只有 session-check 命中时才更新 `handoff.md`。
8. 结束本轮实现前执行 `python3 .my-project/scripts/harness.py closeout`，让 durable facts、review feedback、tasks freshness 和 promotion 状态自动收尾。
9. 必要时运行 `/session-check`。

## 停止

- 新增依赖、修改认证/权限/API。
- 破坏性数据库操作、删除数据或 migration。
- 修改 secrets、production 部署、不可逆迁移。
- 超出 `spec.md`、需求不清、需要业务决策。
- 同一验证失败 3 次、上下文变差、测试无法运行且风险高。

## 输出

- changed、verified、remaining、blockers。
- 更新 `progress.md`；若需要切 session，再生成或更新 `handoff.md`；功能收尾时写 `final-report.md`。
- 若阻塞，指出需要澄清的文件或问题。
