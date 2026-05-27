# Experience Skill Workflow

用于把已经被验证、预计会重复出现的项目经验提升为项目内 skill。

## 何时提升

- 同类踩坑、绕路或 workaround 预计还会再次出现。
- 本轮形成了非显而易见的命令序列、排障步骤、检查清单或实现套路。
- 经验是项目特有的，放进通用 `AGENTS.md` 过重，但只写一条 lessons 又不足以指导下次执行。
- 该经验已经被验证有效，且能够写成“下次该怎么做”的步骤。

以下情况不要单独建 skill：

- 一次性事故记录或纯事实结论。
- 还没有验证过的猜测。
- 只对当前一次改动有用、以后大概率不会复用的临时说明。

## 存放位置

- 写到当前工具原生的项目内 skill 目录。
- 对 Codex 项目，默认使用 `.agents/skills/<skill-slug>/SKILL.md`。
- 若已有覆盖同类经验的 skill，优先更新，不要重复创建。

## Skill 最小结构

- frontmatter:
  - `name`
  - `description`
  - `compatibility`（可选）
  - `metadata.source` / `metadata.updated_at`（建议）
- 正文建议至少包含：
  - `适用场景`
  - `何时使用`
  - `开始前先读`
  - `执行步骤`
  - `项目特例或禁忌`
  - `完成后同步`

## 写作要求

- 面向项目内的未来 agent，用中文写清楚“什么时候触发、按什么顺序做、哪些坑不要再踩”。
- 重点写步骤、判断条件、验证方式和边界，不要堆长篇背景故事。
- 说明这份 skill 依赖哪些项目事实源，例如 `.my-project/PROJECT.md`、`.my-project/RUNBOOK.md`、某个目录约定或某条命令。

## 同步要求

- 在 `.my-project/memory/lessons-learned.md` 里保留一句摘要和 skill 路径，方便检索。
- 在最近一次 `.my-project/SESSION_SUMMARY.md` 中说明本轮新建或更新了哪个项目内 skill。
- 若 skill 里涉及稳定设计选择或运维步骤，也同步更新 `.my-project/DECISIONS.md` 或 `.my-project/RUNBOOK.md`，不要只把事实藏在 skill 中。
- 若该经验还不能安全判断落点，先写入 `.harness/pending-review.md`，再由 closeout / memory update 分类提升。
- 不要把项目专属 skill 自动上升为 bootstrap common 模板；只有跨项目复用且经过人工确认的经验才进入模板层。
