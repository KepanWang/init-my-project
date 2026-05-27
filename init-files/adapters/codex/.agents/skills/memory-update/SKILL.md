---
name: "memory-update"
description: "工作完成后更新长期项目 memory；如果本轮形成了稳定、可复用的项目经验，也要创建或更新项目内 skill。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/update-memory.md"
---

# Memory Update

使用此 skill，在工作完成后更新长期项目 memory。

遵循 `.my-project/workflows/update-memory.md`。若本轮经验已经达到“项目特有、可操作、可复用”的程度，再补读 `.my-project/workflows/experience-skill.md`，把它提升为项目内 skill。避免让 `AGENTS.md` 膨胀；只提升稳定、长期有效的协作规则。

检查 session summaries、retrospectives、lessons、decisions、runbook、现有 `.agents/skills/` 项目内 skills 和 `.harness/pending-review.md` 候选内容。将每项更新分类为 feature-only、cross-feature lesson、project-local skill、durable decision、operational procedure 或 long-lived collaboration rule。

只有在确有依据时才更新对应文件。若要创建项目内 skill，优先更新已有 skill，不要重复造轮子；同时把摘要和 skill 路径同步到 `.my-project/memory/lessons-learned.md`。该 skill 只处理 auto-closeout 无法安全分类的 durable facts；修改 `AGENTS.md` 这类高优先级规则文件前先询问。
