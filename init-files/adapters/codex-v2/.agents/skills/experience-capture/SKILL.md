---
name: "experience-capture"
description: "当一次调研、排障、实现或复盘形成了可复用的项目经验时，创建或更新项目内 skill，并同步精简结论到 lessons 和 session summary。遇到重复踩坑、非显而易见的命令序列、项目特有调试套路或稳定 workaround 时务必使用。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: "workflows/experience-skill.md"
---

# Experience Capture

使用此 skill，把已经被验证、以后还会复用的项目经验提升为本地 Codex skill。

遵循 `.my-project/workflows/experience-skill.md` 和 `AGENTS.md`。先确认这份经验值得沉淀：

- 它是项目特有的。
- 它已经被验证有效。
- 它能写成明确步骤、检查单、调试树或命令序列。
- 它不是一次性备注。

默认把 skill 写到 `.agents/skills/<skill-slug>/SKILL.md`。优先更新已有 skill，而不是创建多个近似版本。

生成或更新 skill 时：

- 用中文写清楚适用场景、何时使用、开始前先读、执行步骤、项目禁忌和完成后同步。
- 在描述里把触发语境写得足够明确，让未来 agent 在类似任务里愿意使用它。
- 引用相关事实源，例如 `.my-project/PROJECT.md`、`.my-project/RUNBOOK.md`、某个目录约定、某个验证命令或某份 retrospective。
- 不要把一次性的聊天上下文直接复制进 skill。

完成后还要做两件事：

1. 在 `.my-project/memory/lessons-learned.md` 里保留一句摘要和 skill 路径。
2. 在最近一次 `.my-project/SESSION_SUMMARY.md` 里说明本轮新建或更新了哪个 skill。
