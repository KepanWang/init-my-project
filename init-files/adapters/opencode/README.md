此 adapter 为 OpenCode 项目导出两层内容。

- `.specify/`: 受支持 OpenCode 集成对应的 vendored Spec Kit scaffold。
- `.opencode/command/`: 由 OpenCode 集成生成的 vendored Spec Kit command 文件。
- `.opencode/commands/`: 仓库维护的 workflow wrapper，回指 `workflows/`。

当 Spec Kit 变化时，应基于真实 `specify init --integration opencode` 输出刷新 vendored scaffold。除非变更本来就是仓库专属，不要手改生成文件。
