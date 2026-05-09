# Discovery Workflow

需求或项目上下文不清时使用。默认只产出 draft；除非用户要求，不改文件。

## 步骤

- 读取相关事实源。
- 澄清：目标、用户、结果、场景、范围、non-goals、验收标准。
- 记录：关键流程、业务规则、边界、风险、技术栈、命令、外部依赖、部署、安全/凭证/数据规则、no-go、agent 偏好。
- 区分已确认事实和假设。
- 输出 `Requirement Discovery Draft`，并判断是否可进入 `/spec-prep`。

## 输出

```md
# Requirement Discovery Draft

## 问题

## 用户

## 目标

## 用户场景

## 功能需求

## 技术上下文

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

## 业务规则

## 安全与 Guardrails

- Data/credential handling:
- No-go areas:
- Agent preferences:

## 边界情况

## Non-Goals

## 验收标准

## 初始任务或里程碑

## 未决问题

## 是否可进入 Spec

- Yes/No:
- 原因:
```
