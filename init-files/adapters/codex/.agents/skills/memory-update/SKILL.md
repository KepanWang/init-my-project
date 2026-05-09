---
name: "memory-update"
description: "工作完成后更新长期项目 memory。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/update-memory.md"
---

# Memory Update

使用此 skill，在工作完成后更新长期项目 memory。

遵循 `workflows/update-memory.md`。避免让 `AGENTS.md` 膨胀；只提升稳定、长期有效的协作规则。

检查 session summaries、retrospectives、lessons、decisions、runbook 和 `.harness/pending-review.md` 候选内容。将每项更新分类为 feature-only、cross-feature lesson、durable decision、operational procedure 或 long-lived collaboration rule。

只有在确有依据时才更新对应文件。该 skill 只处理 auto-closeout 无法安全分类的 durable facts；修改 `AGENTS.md` 这类高优先级规则文件前先询问。
