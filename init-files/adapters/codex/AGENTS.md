# AGENTS.md

本项目使用 Harness + Speckit + Codex skills。主会话默认是 CEO/orchestrator：负责目标、阶段、风险和调度；具体产品判断、架构判断、实现、测试、review 优先交给对应 subagent。

## Read Set

默认最多读取 5 个治理工件：`AGENTS.md`、`.harness/state.json`、当前 feature 必要片段或摘要、`.my-project/TASKS.jsonl` active window、`.my-project/SESSION_SUMMARY.md`。
需要快速理解项目结构时，先读 `.my-project/raw/README.md` 和相关域索引。
主会话默认只读治理摘要、路径和必要片段；完整 spec/plan/tasks、Speckit 长步骤和大范围 artifact 由对应 skill 或 subagent 读取。

## Facts Priority

用户指令 > 当前 active goal > 当前 feature `spec.md` > `plan.md` > `tasks.md` > `.specify/memory/constitution.md` > `AGENTS.md` > `.harness/state.json` > `.my-project/PROJECT.md`/`.my-project/DECISIONS.md`/`.my-project/TASKS.jsonl`/`.my-project/SESSION_SUMMARY.md` > `.my-project/RUNBOOK.md` > `.my-project/raw/*` > `.my-project/memory/lessons-learned.md` > tool / skill。

## Core Rules

- Harness 是法则层；不要绕过 `.harness/state.json`、gate 和 closeout 直接推进阶段。
- 新会话或新工作段开始时，先判断是否需要 `$using-harness` 和 `$goal-setting`；目标未完成时继续目标，设定新目标时把旧目标归档。
- 进入 Speckit 阶段时必须显式调用对应 skill：`$speckit-specify`、`$speckit-clarify`、`$speckit-plan`、`$speckit-tasks`、`$speckit-analyze`；不要把这些阶段简化成普通的 plan 或 task list。
- Speckit skill 遇到 mandatory Harness hook 时，直接运行对应 `python3 .my-project/scripts/harness.py ...` 命令；不要只输出 `EXECUTE_COMMAND`。
- Speckit 核心阶段必须串行：`specify -> clarify -> plan -> tasks -> analyze -> implement`；不得并行派发 planner/tasks/analyzer/engineer。
- analyze 若发现 CRITICAL/HIGH 或大量结构性问题，调度 planner 或对应 subagent 修正，再重新运行 `$speckit-analyze`，直到通过后才 implement。
- accepted discovery 必须写入 `.harness/intake/discovery.md`，再运行 `python3 .my-project/scripts/harness.py ensure-discovery`。
- `specs/<feature>/tasks.md` 是任务唯一 canonical source；`.my-project/TASKS.jsonl` 只保留 active window 派生活动工作集。
- 小修改若不需要改 spec，可直接执行，但默认补最小回归验证。
- 若修改需要改 spec，先生成 `delta_scope`，后续只改受影响的 spec / plan / tasks 片段，不全量重写。
- 复杂或有风险的实现完成后，先调度 reviewer 做需求一致性与代码质量 review，再调度 tester 做验证。
- 新建或修改 skill 时，使用 `$skill-development`，并优先由 subagent 执行触发测试、baseline 对照和压力测试。
- 主会话派工时给出目标、必读路径、允许读取范围和输出契约；除 subagent 不可用、任务极小或解除阻塞所需外，不自行吞下完整长文。
- 人工验收反馈必须写入 `.harness/intake/review-feedback.md`，并同步 review feedback 状态；不要只留在聊天里。
- 进入 feature 实现、复验或 feature closeout 前，必须确保 `tasks.md -> .my-project/TASKS.jsonl` 已同步且未 stale。
- 无 feature 的项目治理、文档、小修改收尾走 session closeout；有 feature 的实现收尾走 feature closeout。
- `.harness/pending-review.md` 未处理候选项会阻断 closeout。
- 不要把项目专属经验、个人偏好或一次性 workflow 直接提升进 common 模板；先放入 lessons、pending review 或项目内 skill。
- durable 文件保留索引和最近有效条目；旧决策、runbook 细节和 lessons 归档或移入 feature retrospective / project skill。

## Stop Conditions

新增依赖、改认证/权限/API、破坏性 DB/migration、改 secrets、production 部署、超出 spec、同一验证失败 3 次、需业务决策时停止并询问。

## Done Criteria

required tasks 完成；验证通过或明确说明无法运行；`.my-project/TASKS.jsonl`、`.my-project/SESSION_SUMMARY.md`、相关 durable facts 已同步；`python3 .my-project/scripts/harness.py closeout` 已完成。该命令会按 `.harness/state.json.current_feature` 自动选择 session closeout 或 feature closeout。
