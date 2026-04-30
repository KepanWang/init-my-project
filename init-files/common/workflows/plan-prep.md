# Plan Prep Workflow

把 `spec.md` 整理成给 `/speckit.plan` 的技术计划输入。

## Steps

- 读取当前 feature 的 `spec.md`，必要时补读 `PROJECT.md`、`DECISIONS.md`、`RUNBOOK.md`、相关代码结构和已有约束。
- 提炼需求摘要、技术约束、架构方向、数据模型、接口、安全、验证策略、non-goals、风险与 open questions。
- 不直接写实现代码；只为 `/speckit.plan` 准备更好的计划输入。
- 输出 `Plan Prep Draft` 和建议的 `/speckit.plan` prompt。

## Output

```md
# Plan Prep Draft

## 1. Feature

当前 feature：

`specs/<feature>`

## 2. Requirement Summary

基于 `spec.md`，本功能需要实现：

- ...

## 3. Technical Constraints

项目已有技术约束：

- Frontend:
- Backend:
- Database:
- Auth:
- Storage:
- Deployment:
- Testing:

## 4. Architecture Direction

建议采用：

- ...

## 5. Data Model Considerations

需要考虑的数据对象：

- ...

## 6. API / Interface Considerations

需要设计的接口：

- ...

## 7. Permission / Security Considerations

权限和安全要求：

- ...

## 8. Validation Strategy

实现后需要验证：

- Unit tests:
- Integration tests:
- E2E tests:
- Build:
- Lint / typecheck:

## 9. Non-Goals

技术方案中不要实现：

- ...

## 10. Risks and Open Questions

进入 `/speckit.plan` 前还需要确认：

- ...

## 11. Suggested `/speckit.plan` Prompt

/speckit.plan

请基于当前 feature 的 `spec.md` 制定技术实现计划。

技术约束：
- ...

实现要求：
- ...

测试要求：
- ...

明确不要做：
- ...
```
