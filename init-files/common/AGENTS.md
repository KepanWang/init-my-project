# AGENTS.md

本项目使用 Harness 维护项目事实、阶段门禁、任务同步和会话收尾。工具专属命令、skills 或多角色协作规则由对应 profile 的 tooling 文档或 profile AGENTS 承载。

## Read Set

默认最多读取 5 个治理工件：`AGENTS.md`、`.harness/state.json`、当前 feature 必要片段或摘要、`.my-project/TASKS.jsonl` active window、`.my-project/SESSION_SUMMARY.md`。
需要快速理解项目结构时，优先读取 `.my-project/raw/README.md` 和相关域索引。
`.my-project/memory/lessons-learned.md` 只在 `.harness/state.json` 标记 `needs_lessons_lookup: true` 时再读。
长步骤文件和完整 feature artifact 按当前 profile 的命令、skill、角色或执行单元渐进读取。

## Facts Priority

用户指令 > 当前 active goal > 当前 feature `spec.md` > `plan.md` > `tasks.md` > `progress.md`/`handoff.md` > 项目原则/constitution > `AGENTS.md` > `.harness/state.json` > `.my-project/PROJECT.md`/`.my-project/DECISIONS.md`/`.my-project/TASKS.jsonl`/`.my-project/SESSION_SUMMARY.md` > `.my-project/RUNBOOK.md` > `.my-project/raw/*` > `.my-project/memory/lessons-learned.md` > 工具输出。

## Core Rules

- Harness 是法则层；不要绕过 `.harness/state.json`、gate 和 closeout 直接推进阶段。
- 新会话或新工作段开始时，先判断 active goal 是否存在、是否完成、是否需要替换；目标变化要写入 `.my-project/goals/`。
- accepted discovery 必须写入 `.harness/intake/discovery.md`，再运行 `python3 .my-project/scripts/harness.py ensure-discovery`。
- 若存在当前 feature，`specs/<feature>/tasks.md` 是任务唯一 canonical source；`.my-project/TASKS.jsonl` 只保留 active window 派生活动工作集。
- Spec Kit 核心阶段必须串行：`specify -> clarify -> plan -> tasks -> analyze -> implement`；前一阶段 sync/gate 未完成时，不得并行启动后续阶段。
- analyze 若发现 CRITICAL/HIGH 或大量结构性问题，必须先回到对应执行单元修正并重新 analyze，直到通过后才进入 implement。
- 小修改若不需要改 spec，可直接执行，但默认补最小回归验证。
- 若修改需要改 spec，先生成 `delta_scope`，后续只改受影响的 spec / plan / tasks 片段，不全量重写。
- 人工验收反馈必须写入 `.harness/intake/review-feedback.md`，并同步 review feedback 状态；不要只留在聊天里。
- 进入 feature 实现、复验或 feature closeout 前，必须确保 `tasks.md -> .my-project/TASKS.jsonl` 已同步且未 stale。
- 无 feature 的项目治理、文档、小修改收尾走 session closeout；有 feature 的实现收尾走 feature closeout。
- `.harness/pending-review.md` 是 durable knowledge staging 区；未处理候选项会阻断 closeout。
- 当项目结构、模块职责或重要入口变化时，必须同步更新 `.my-project/raw/` 索引。
- 不要把项目专属经验、个人偏好或一次性 workflow 直接提升进 common 模板；先放入 lessons、pending review 或项目内 skill，确认可复用后再考虑上升。
- durable 文件保留索引和最近有效条目；旧决策、runbook 细节和 lessons 归档或移入 feature retrospective / project skill。
- `specs/<feature>/handoff.md` 只在 session-check 判断需要时生成；平时依赖 `.harness/state.json`、当前 `specs/<feature>/` 和 `.my-project/SESSION_SUMMARY.md`。
- 自动维护的 Markdown 只改 `HARNESS` 受控区块；自由笔记区留给人工记录。

## Stop Conditions

新增依赖、改认证/权限/API、破坏性 DB/migration、改 secrets、production 部署、超出 spec、同一验证失败 3 次、需业务决策时停止并询问。

## Done Criteria

required tasks 完成；验证通过或明确说明无法运行；`.my-project/TASKS.jsonl`、`.my-project/SESSION_SUMMARY.md`、相关 durable facts 已同步；`python3 .my-project/scripts/harness.py closeout` 已完成。该命令会按 `.harness/state.json.current_feature` 自动选择 session closeout 或 feature closeout。
