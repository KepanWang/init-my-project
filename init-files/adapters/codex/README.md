此 adapter 为 Codex 项目导出三层内容。

- `.specify/`: 受支持 Codex 集成对应的 vendored Spec Kit scaffold。
- `.specify/extensions/harness/`: 项目级 harness gates、state sync 和 closeout hooks。
- `.agents/skills/speckit-*`: 由 Codex 集成生成的 vendored Spec Kit skills。
- `.agents/skills/{discovery,spec-prep,plan-prep,autopilot,review-qa,session-handoff,memory-update,experience-capture}`: 仓库维护的 workflow skills，回指 `workflows/`。
- `docs/roles/{cto,worker}.md`: 角色章程；共享 `AGENTS.md` 之外的岗位职责在这里定义。
- `scripts/codex-session-lib.sh`: 共享的 session 记录与恢复辅助函数。
- `scripts/run-worker*.sh`、`scripts/run-cto*.sh`: 调用 `codex exec` / `codex exec resume` 的薄启动脚本，用于标准化 worker / CTO 会话入口与续跑。
- `docs/tooling/codex.md`: Codex App / CLI 的推荐使用方式。

运行过程中新增的项目经验 skill 也应直接写在 `.agents/skills/` 下，与这些 bootstrap skills 并列保存。

当前 Spec Kit Codex 集成导出的是 `.agents/skills`，不是旧的 `.codex` 布局。升级 Spec Kit 时，应基于真实 `specify init --integration codex` 输出刷新 vendored scaffold。
