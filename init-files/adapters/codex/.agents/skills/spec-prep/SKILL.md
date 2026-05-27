---
name: "spec-prep"
description: "把 discovery 输出整理成适用于 Spec Kit 或等效 specification 流程的干净 prompt。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: ".my-project/workflows/spec-prep.md"
---

# Spec Prep

使用此 skill，把 discovery 输出整理成适用于 Spec Kit 或项目所选 specification 流程的干净 prompt。

遵循 `.my-project/workflows/spec-prep.md`。只保留最终决策，并明确保留 open questions。

优先读取 `.harness/intake/discovery.md`、`.my-project/PROJECT.md` 和用户提供的需求。删除 brainstorming、重复讨论和未解决的备选方案。保留已确认的 decisions、requirements、business rules、non-goals、acceptance criteria 和 open questions。

输出适用于 `/speckit.specify` 或等效 specification 流程的 `Spec Prompt`。
