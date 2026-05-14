# Spec Prep Workflow

把已确认的 discovery 内容整理成给 `/speckit.specify` 的干净 prompt。

## 步骤

- 优先读取 `.harness/intake/discovery.md` 和 `.my-project/PROJECT.md` 中已接受的事实。
- 删除头脑风暴、重复讨论和未选方案。
- 保留最终决策、约束、assumptions 和 open questions。
- 让 acceptance criteria 可验证。
- 输出 `Spec Prompt`。

## 输出

```md
# Spec Prompt

## 功能名

## 背景

## 用户

## 需求

## 业务规则

## 验收标准

## 范围外

## 未决问题
```
