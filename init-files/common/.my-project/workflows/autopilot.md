# Autopilot Workflow

用于自主实现；不替代 `spec.md`、`plan.md`、`tasks.md`，只负责在 Harness 规则下推进执行。

## 循环

1. 主会话先读最小治理集：`AGENTS.md`、`.harness/state.json`、`.my-project/TASKS.jsonl` active window，必要时再补读 `.my-project/raw/README.md`、`.my-project/PROJECT.md` 或 `.my-project/RUNBOOK.md`。
2. 主会话只负责判断阶段、挑选最小任务、指定必读路径和读取范围，并按当前 profile 的角色、命令、skill 或执行单元调度具体工作。
3. 若下一步属于 `specify / clarify / plan / tasks / analyze` 阶段，必须显式调用当前 profile 对应的 Spec Kit 入口，不要用普通 planning 或临时 task list 替代。
4. Spec Kit 核心阶段必须串行：`specify -> clarify -> plan -> tasks -> analyze -> implement`；前一阶段的 sync/gate 未通过时，不得启动后续 subagent/command。
5. analyze 若返回 CRITICAL/HIGH 或大量结构性问题，先派 planner/对应执行单元修正 spec/plan/tasks，再重新 sync 和 analyze；只有 analyze passed 才能进入 implement。
6. 若当前是 patch，直接执行最小改动；若当前是 spec-change，先确保 `delta_scope` 已写入 `.harness/state.json`。
7. engineer 完成后，reviewer 先做 spec compliance，再做 code quality；有问题则回到 engineer 或 planner。
8. tester 执行已记录验证命令、回归和验收检查。
9. 能修就修；不能修就记录 blocker。
10. 更新 `progress.md`、`.my-project/TASKS.jsonl` 和 `.my-project/SESSION_SUMMARY.md` 的相关状态；只有 session-check 命中时才更新 `handoff.md`。
11. 结束本轮工作前执行 `python3 .my-project/scripts/harness.py closeout`，让 durable facts、review feedback、tasks freshness 和 promotion 状态自动收尾；无 current feature 时自动走 session closeout，有 current feature 时自动走 feature closeout。
12. 必要时运行 `/session-check`。

## 停止

- 新增依赖、修改认证/权限/API。
- 破坏性数据库操作、删除数据或 migration。
- 修改 secrets、production 部署、不可逆迁移。
- 超出 `spec.md`、需求不清、需要业务决策。
- 同一验证失败 3 次、上下文变差、测试无法运行且风险高。

## 输出

- changed、reviewed、verified、remaining、blockers。
- 更新 `progress.md`；若需要切 session，再生成或更新 `handoff.md`；功能收尾时写 `final-report.md`。
- 若阻塞，指出需要澄清的文件或问题。
