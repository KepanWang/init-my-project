# Plan Prep Workflow

把 `spec.md` 整理成给 `/speckit.plan` 的技术计划输入。

## Read Set

- 读取当前 `spec.md`。
- 按需补读 `AGENTS.md`、`.harness/state.json`、`.my-project/PROJECT.md`、`.my-project/RUNBOOK.md`、`.my-project/DECISIONS.md`。

## 步骤

- 提炼需求摘要、技术约束、架构方向、接口/数据对象、安全边界、验证策略、non-goals、风险和 open questions。
- 明确 `./.my-project/scripts/validate.sh` 是否足够，还是需要补充项目专属验证命令。
- 不直接写实现代码；只为 `/speckit.plan` 准备高质量输入。
- 如发现 `spec.md` 仍含关键占位或 `NEEDS CLARIFICATION`，先阻止进入 `/speckit.plan`。

## 输出

```md
# Plan Prep Draft
Current feature: `specs/<feature>`

Requirements summary:
- ...

Technical constraints:
- Runtime:
- Frameworks:
- Storage:
- Deployment:
- Testing:
- Validate command:

Architecture direction:
- ...

Data / interface:
- ...

Security / guardrails:
- ...

Validation strategy:
- Validate all:
- Focused tests:
- Extra checks:

Non-goals:
- ...

Risks / open questions:
- ...

Suggested `/speckit.plan` prompt:
/speckit.plan
```
