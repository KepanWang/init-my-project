# Review Workflow

代码审查，优先由 reviewer subagent 执行，并优先输出 findings。

## 顺序

1. Spec compliance：检查实现是否严格覆盖需求、plan 和 tasks，不多做也不少做。
2. Code quality：检查结构、命名、错误处理、测试、安全、迁移和部署风险。
3. 若有 Critical 或 Major，交回 engineer 或 planner 修正后重新 review。

## 检查项

- 需求一致性、架构适配、小改动原则。
- 错误处理、测试、安全/密钥、文档。
- migration/deploy 风险。

## 输出

```md
# Review 报告

## 摘要

## Findings

### Critical

### Major

### Minor

## 验证

## 建议

- approve / request changes / blocked
```
