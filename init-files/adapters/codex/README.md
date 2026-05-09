此 adapter 为 Codex 项目导出三层内容。

- `.specify/`: 受支持 Codex 集成对应的 vendored Spec Kit scaffold。
- `.specify/extensions/harness/`: 项目级 harness gates、state sync 和 closeout hooks。
- `.agents/skills/speckit-*`: 由 Codex 集成生成的 vendored Spec Kit skills。
- `.agents/skills/{discovery,spec-prep,plan-prep,autopilot,review-qa,session-handoff,memory-update}`: 仓库维护的 workflow skills，回指 `workflows/`。
- `docs/tooling/codex.md`: Codex App / CLI 的推荐使用方式。

当前 Spec Kit Codex 集成导出的是 `.agents/skills`，不是旧的 `.codex` 布局。升级 Spec Kit 时，应基于真实 `specify init --integration codex` 输出刷新 vendored scaffold。
