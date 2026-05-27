此 adapter 为 Codex 项目导出三层内容。

- `.specify/`: 受支持 Codex 集成对应的 vendored Spec Kit scaffold。
- `.specify/extensions/harness/`: 项目级 Harness gates、state sync、analyze gate 和 closeout hooks。
- `.agents/skills/speckit-*`: 由 Codex 集成生成的 vendored Spec Kit skills。
- `.agents/skills/{using-harness,goal-setting,skill-development,discovery,spec-prep,plan-prep,autopilot,review-qa,session-handoff,memory-update,experience-capture,project-index}`: 仓库维护的 workflow skills，回指 `.my-project/workflows/` 或 `.my-project/raw/`。
- `.my-project/docs/roles/`: CEO/orchestrator、product-manager、cto、customer-manager、planner、analyzer、engineer、tester、reviewer 等操控框架角色文档。
- `.my-project/docs/tooling/codex.md`: Codex App / CLI 使用说明。

不再导出外部 `run-worker*.sh` / `run-cto*.sh` 子进程脚本；主会话在 Harness 约束下直接调度内建 subagent。

运行过程中新增的项目经验 skill 也应直接写在 `.agents/skills/` 下，与这些 bootstrap skills 并列保存。

当前 Spec Kit Codex 集成导出的是 `.agents/skills`，不是旧的 `.codex` 布局。升级 Spec Kit 时，应基于真实 `specify init --integration codex` 输出刷新 vendored scaffold。
