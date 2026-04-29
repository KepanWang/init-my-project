# Discovery Workflow

需求或项目上下文不清时使用。默认只产出 draft；除非用户要求，不改文件。

## Steps

- 读相关 source of truth。
- 澄清：目标、用户、结果、场景、范围、non-goals、验收标准。
- 捕获：关键流程、业务规则、边界、风险、技术栈、命令、外部依赖、部署、安全/凭证/数据规则、no-go、agent 偏好。
- 区分 confirmed facts 与 assumptions。
- 输出 `Requirement Discovery Draft`，并判断是否可进入 `/spec-prep`。

## Output

```md
# Requirement Discovery Draft

## Problem

## Users

## Goals

## User Scenarios

## Functional Requirements

## Technical Context

- Runtime/language:
- Frameworks:
- Package manager:
- Entry points:
- Install command:
- Dev command:
- Test command:
- Lint command:
- Format command:
- Build command:
- External services/data stores/APIs:
- Deployment target:
- Environment gaps:

## Business Rules

## Security And Guardrails

- Data/credential handling:
- No-go areas:
- Agent preferences:

## Edge Cases

## Non-Goals

## Acceptance Criteria

## Initial Tasks Or Milestones

## Open Questions

## Ready For Spec

- Yes/No:
- Why:
```
