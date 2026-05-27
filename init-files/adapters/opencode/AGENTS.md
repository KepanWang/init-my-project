# AGENTS.md

本项目使用 Harness + Speckit + OpenCode commands。Harness 负责项目事实、阶段门禁、任务同步和会话收尾；OpenCode 命令负责把这些规则接入日常操作。

## Read Set

默认最多读取 5 个治理工件：`AGENTS.md`、`.harness/state.json`、当前 feature 必要片段或摘要、`.my-project/TASKS.jsonl` active window、`.my-project/SESSION_SUMMARY.md`。
需要快速理解项目结构时，先读 `.my-project/raw/README.md` 和相关域索引。
主交互默认只读治理摘要、路径和必要片段；完整 spec/plan/tasks、Speckit 长步骤和大范围 artifact 由对应 command/agent 执行。

## Facts Priority

用户指令 > 当前 active goal > 当前 feature `spec.md` > `plan.md` > `tasks.md` > `.specify/memory/constitution.md` > `AGENTS.md` > `.harness/state.json` > `.my-project/PROJECT.md`/`.my-project/DECISIONS.md`/`.my-project/TASKS.jsonl`/`.my-project/SESSION_SUMMARY.md` > `.my-project/RUNBOOK.md` > `.my-project/raw/*` > `.my-project/memory/lessons-learned.md` > tool / command。

## Core Rules

- Harness 是法则层；不要绕过 `.harness/state.json`、gate 和 closeout 直接推进阶段。
- 新会话或新工作段开始时，先判断 active goal 是否存在、是否完成、是否需要替换；目标变化要写入 `.my-project/goals/`。
- 进入 Speckit 阶段时使用对应命令：`/speckit.specify`、`/speckit.clarify`、`/speckit.plan`、`/speckit.tasks`、`/speckit.analyze`；不要把这些阶段简化成普通 plan 或 task list。
- Speckit command 遇到 mandatory Harness hook 时，直接运行对应 `python3 .my-project/scripts/harness.py ...` 命令；不要只输出 `EXECUTE_COMMAND`。
- Speckit 核心阶段必须串行：`specify -> clarify -> plan -> tasks -> analyze -> implement`；不得并行派发 tasks/analyze/implement。
- analyze 若发现 CRITICAL/HIGH 或大量结构性问题，先回到 plan/tasks 修正，再重新运行 `/speckit.analyze`，直到通过后才 implement。
- accepted discovery 必须写入 `.harness/intake/discovery.md`，再运行 `python3 .my-project/scripts/harness.py ensure-discovery`。
- `specs/<feature>/tasks.md` 是任务唯一 canonical source；`.my-project/TASKS.jsonl` 只保留 active window 派生活动工作集。
- 小修改若不需要改 spec，可直接执行，但默认补最小回归验证。
- 若修改需要改 spec，先生成 `delta_scope`，后续只改受影响的 spec / plan / tasks 片段，不全量重写。
- 实现完成后先做 review，再做 QA；review feedback 必须进入 Harness 闭环。
- 大块实现、review、QA 或文档修订交给对应 OpenCode command/agent；主交互保留目标、阶段、风险和 closeout 判断。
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
