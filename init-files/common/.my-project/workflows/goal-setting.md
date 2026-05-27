# Goal Setting Workflow

用于把模糊愿望收敛成可持续跟进的 active goal。

## 何时使用

- 用户要启动一个项目、阶段、长期任务或多轮对话目标。
- 当前目标不清，导致后续 spec、plan 或实现难以判断优先级。
- 用户明确要求设置、替换、完成或取消 goal。

## 步骤

1. 读取 `AGENTS.md`、`.harness/state.json`、`.my-project/goals/active.md` 和 `.my-project/SESSION_SUMMARY.md`。
2. 用简短问题确认：目标结果、完成标准、边界、不做什么、时间或预算约束、风险、验证方式。
3. 如果已有未完成目标，先说明它会被继续、完成、取消或归档；不要静默覆盖。
4. 写入 `.my-project/goals/active.md` 的 `goal-current` 区块。
5. 更新 `.harness/state.json` 的 `active_goal` 字段。
6. 只有当用户明确要求使用 Codex goal 能力时，才创建或更新当前对话 goal。
7. 目标完成、取消或被新目标替代时，把旧目标追加到 `.my-project/goals/history.md`。

## 好目标标准

- 一句话说明要达成的业务或交付结果。
- 有可验证的 done criteria。
- 明确不包含哪些事情。
- 能指导后续 discovery、spec、plan、tasks 和 review。
- 足够小，可以在一个阶段内推进；太大时拆成阶段 goal。

## 输出

- active goal summary
- done criteria
- constraints / out of scope
- verification
- next workflow step
