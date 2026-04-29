# Session Check Workflow

判断当前 session 是否还能继续。

## Checks

- 接近 20-30 轮。
- 重复失败或调试循环。
- 上下文冲突、污染、角色混杂。
- 刚完成里程碑。
- 下一步是 review、QA、deploy、migration。
- source-of-truth 未更新。

## Output Categories

- `continue`: 可继续。
- `handoff-recommended`: 完成当前小步后交接。
- `handoff-required`: 立即停止并交接。
- `blocked`: 说明 blocker 和所需信息。
