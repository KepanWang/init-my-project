# Goal Setting

目标是跨会话的方向锚点，不替代 `spec.md` 或 `tasks.md`。

推荐在项目启动、阶段切换或用户要求长期跟进时使用 `$goal-setting`。目标会写入 `.my-project/goals/active.md`，历史目标写入 `.my-project/goals/history.md`。若用户明确要求使用 Codex goal 能力，再同步调用对应 goal 工具。

目标生效后，后续 discovery、spec、plan、tasks、review 都应检查它是否仍然成立；如果目标完成或被替代，先归档再设新目标。
