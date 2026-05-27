# AGENTS.md

本项目采用三层结构：主会话负责 CEO/orchestrator 调度，Harness 负责立法，Speckit 负责在各阶段提供专业技能。

## Read Set

默认最多读取 5 个治理工件：`AGENTS.md`、`.harness/state.json`、当前 feature 主文档、`.my-project/TASKS.jsonl`、`.my-project/SESSION_SUMMARY.md`。  
需要快速理解项目结构时，优先读取 `.my-project/raw/README.md` 和相关域索引。  
`.my-project/memory/lessons-learned.md` 只在 `.harness/state.json` 标记 `needs_lessons_lookup: true` 时再读。

## Facts Priority

用户指令 > 当前 active goal > 当前 feature `spec.md` > `plan.md` > `tasks.md` > `progress.md`/`handoff.md` > `.specify/memory/constitution.md` > `AGENTS.md` > `.harness/state.json` > `.my-project/PROJECT.md`/`.my-project/DECISIONS.md`/`.my-project/TASKS.jsonl`/`.my-project/SESSION_SUMMARY.md` > `.my-project/RUNBOOK.md` > `.my-project/raw/*` > `.my-project/memory/lessons-learned.md` > tool / skill。

## Core Rules

- Harness 是法则层；不要绕过 `.harness/state.json`、gate 和 closeout 直接推进阶段。
- Speckit 是技能层；`discovery / specify / plan / tasks / analyze` 都应在 Harness 规则下执行。
- 进入 Speckit 阶段时必须显式调用对应 skill：`$speckit-specify`、`$speckit-clarify`、`$speckit-plan`、`$speckit-tasks`、`$speckit-analyze`；不要把这些阶段简化成普通的 plan 或 task list。
- 新会话或新工作段开始时，先判断是否需要 `$using-harness` 和 `$goal-setting`；目标未完成时继续目标，设定新目标时把旧目标归档。
- 主会话保持 CEO/orchestrator 视角：负责目标、阶段、风险和调度；具体产品判断、架构判断、实现、测试、review 优先交给对应 subagent。
- 复杂或有风险的实现完成后，先调度 reviewer 做需求一致性与代码质量 review，再调度 tester 做验证；review feedback 必须进入 Harness 闭环。
- 新建或修改 skill 时，使用 `$skill-development`，并优先由 subagent 执行触发测试、baseline 对照和压力测试，避免主会话吞掉大量测试上下文。
- `specs/<feature>/tasks.md` 是任务唯一 canonical source；`.my-project/TASKS.jsonl` 只是派生活动工作集，不允许手工改写其结构。
- 小修改若不需要改 spec，可直接执行，但默认补最小回归验证。
- 若修改需要改 spec，先生成 `delta_scope`，后续只改受影响的 spec / plan / tasks 片段，不全量重写。
- accepted discovery 必须写入 `.harness/intake/discovery.md`，再运行 `python3 .my-project/scripts/harness.py ensure-discovery`。
- 人工验收反馈必须写入 `.harness/intake/review-feedback.md`，并同步 review feedback 状态；不要只留在聊天里。
- 进入 implement / reverify / closeout 前，必须确保 `tasks.md -> .my-project/TASKS.jsonl` 已同步且未 stale。
- `.harness/pending-review.md` 是 durable knowledge staging 区；未处理候选项会阻断 closeout。
- 当项目结构、模块职责或重要入口变化时，必须同步更新 `.my-project/raw/` 索引。
- 不要把项目专属经验、个人偏好或一次性 workflow 直接提升进 common 模板；先放入 lessons、pending review 或项目内 skill，确认可复用后再考虑上升。
- `specs/<feature>/handoff.md` 只在 session-check 判断需要时生成；平时依赖 `.harness/state.json`、当前 `specs/<feature>/` 和 `.my-project/SESSION_SUMMARY.md`。
- 自动维护的 Markdown 只改 `HARNESS` 受控区块；自由笔记区留给人工记录。

## Stop Conditions

新增依赖、改认证/权限/API、破坏性 DB/migration、改 secrets、production 部署、超出 spec、同一验证失败 3 次、需业务决策时停止并询问。

## Done Criteria

required tasks 完成；验证通过或明确说明无法运行；`.my-project/TASKS.jsonl`、`.my-project/SESSION_SUMMARY.md`、相关 durable facts 已同步；`python3 .my-project/scripts/harness.py closeout` 已完成。
