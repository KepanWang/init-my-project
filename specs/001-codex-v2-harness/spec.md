# Feature Specification: Codex V2 Harness Scaffold

**Feature Branch**: `001-codex-v2-harness`  
**Status**: Draft

## Summary

为 `init-my-project` 增加 `--v2` 的 Codex 专属脚手架模式。  
V2 不替代 V1，而是在 V1 保持可用的前提下，导出一套以 `Harness` 为法则框架、以 `Speckit` 为技能框架、以 `orchestrator + subagents` 为操控框架的项目模板。

## 1. Requirement and Boundary

- Goal:
  - 支持 `init-my-project <target> codex --v2`
  - 支持 `init-my-project <target> codex-full --v2`
  - 为导出的项目提供清爽根目录、完整 Harness、Codex 内建 subagent 协作规则、项目索引体系，以及 `tasks.md -> TASKS.jsonl` 的正式一致性机制
- Non-goals:
  - 不迁移到 OpenSpec
  - 不替换或破坏 V1 的 `codex` / `codex-full`
  - 不给 `minimal`、`common`、`opencode`、`opencode-full` 增加 `--v2`
  - 不把 Spec Kit 的 `spec.md / plan.md / tasks.md` 改成另一套文档体系

## 2. Module Structure

- CLI / profile selection:
  - `init-my-project` 入口增加 `--v2`
  - `--v2` 仅允许与 `codex` / `codex-full` 组合
  - 内部通过 V2 manifest 选择独立导出树
- Three-layer exported scaffold:
  - 操控框架：`orchestrator + subagents`
  - 法则框架：`Harness`
  - 技能框架：`Speckit`
- Root layout:
  - `AGENTS.md`
  - `.agents/`
  - `.harness/`
  - `.specify/`
  - `.my-project/`
  - `specs/`
- `.my-project/` contents:
  - `PROJECT.md`
  - `DECISIONS.md`
  - `RUNBOOK.md`
  - `TASKS.jsonl`
  - `SESSION_SUMMARY.md`
  - `path-registry.json`
  - `scripts/`
  - `docs/`
  - `workflows/`
  - `memory/lessons-learned.md`
  - `raw/`

## 3. Harness Modules

### 3.1 State

- Primary file: `.harness/state.json`
- Responsibility:
  - 当前阶段唯一事实源
  - 当前 feature 指针
  - 当前 gate 状态
  - 当前 change mode / delta scope
  - 当前 review feedback 状态
  - 当前 tasks sync freshness 状态
- Required fields:
  - `project_stage`
  - `phase_gates`
  - `current_feature`
  - `active_queue`
  - `last_sync`
  - `validate_command`
  - `change_mode`
  - `delta_scope`
  - `affected_artifacts`
  - `review_feedback_status`
  - `needs_lessons_lookup`
  - `pending_promotions`
  - `pending_conflicts`
  - `tasks_sync`

### 3.2 Intake

- Primary files:
  - `.harness/intake/discovery.md`
  - `.harness/intake/review-feedback.md`
- Responsibility:
  - 把 accepted discovery 与人工验收反馈写成 durable intake
  - 不允许只停留在聊天上下文里

### 3.3 Gates

- Responsibility:
  - 规定阶段能否推进
  - 让 Harness 先于操控层和技能层生效
- Required gates:
  - `discovery -> specify`
  - `spec -> plan`
  - `plan -> tasks`
  - `tasks -> analyze`
  - `analyze -> implement`
  - `implement -> reverify / closeout`
  - `review feedback -> patch or spec-change`
  - `spec-change -> delta-plan/tasks/analyze`
  - `tasks sync freshness` before `implement / reverify / closeout`

### 3.4 Working Set

- Primary file: `.my-project/TASKS.jsonl`
- Responsibility:
  - 只保存当前 feature 的活动工作集
  - 作为主进程的小上下文调度面板
- Rules:
  - `specs/<feature>/tasks.md` 是唯一 canonical source
  - `TASKS.jsonl` 只保留 `todo / in_progress / blocked` 和极少量本轮刚完成但未 closeout 的任务
  - 不保留全历史

### 3.5 Promotion

- Primary file: `.harness/pending-review.md`
- Responsibility:
  - durable knowledge staging 区
  - 暂存无法安全自动分类的经验、决策、runbook、lesson、skill 候选
- Destinations:
  - `.my-project/DECISIONS.md`
  - `.my-project/RUNBOOK.md`
  - `.my-project/memory/lessons-learned.md`
  - `.agents/skills/<slug>/SKILL.md`
  - 或明确拒绝

### 3.6 Closeout

- Primary command:
  - `python3 .my-project/scripts/harness.py closeout`
- Responsibility:
  - 同步阶段、任务、验证、promotion 状态
  - 阻断未完成验证、未处理 review feedback、未处理 promotion 候选和 stale tasks sync

## 4. Core Requirements

- `--v2` 只能与 `codex` / `codex-full` 组合使用
- V2 根目录只导出高频控制层目录与 `AGENTS.md`
- 项目管理与低频辅助资料统一进入 `.my-project/`
- `.harness/` 必须被正式定义为运行时控制面，而不是杂项目录
- `.harness/state.json` 必须是当前阶段唯一事实源
- `specs/<feature>/tasks.md` 必须是任务唯一 canonical source
- `.my-project/TASKS.jsonl` 必须只是派生活动工作集
- `TASKS.jsonl` 与 `tasks.md` 必须有正式 sync / freshness / anti-drift 机制
- Harness 必须补完整，不再只做状态与基础 gate

## 5. Change Handling Model

- Change types:
  - `patch`: 不需要改 spec
  - `spec-change`: 需要改 spec
- `patch` rules:
  - 允许直接执行
  - 默认补最小回归验证
  - 不回 spec / plan
- `spec-change` rules:
  - 必须先生成 `delta_scope`
  - 只允许修改受影响的 spec / plan / tasks 片段
  - 后续 `plan / tasks / analyze` 只处理增量
  - 默认禁止全量重写当前 feature 文档

## 6. Tasks Consistency Contract

- Canonical source:
  - `specs/<feature>/tasks.md`
- Derived view:
  - `.my-project/TASKS.jsonl`
- Sync direction:
  - `tasks.md -> Harness sync -> TASKS.jsonl`
- Required sync triggers:
  - 初次 `tasks.md` 生成后
  - spec 级变化导致任务新增 / 重开 / 关闭后
  - analyze 之后确认需要任务修订后
  - 实现过程中活动状态变化后
  - closeout 前如果任务面发生变化
- Analyze rule:
  - `analyze` 保持只读
  - `analyze` 不直接修改 `tasks.md`
  - 若 analyze 发现任务需改动，交回 `planner` 或用户改 `tasks.md`，然后 Harness 再同步

## 7. Quality And Review Contracts

- TDD / regression minimum:
  - 行为变更、bugfix、功能调整默认需要回归验证
  - 若不补测试或回归验证，必须记录豁免理由
  - 人工验收中的 defect 默认需要最小回归覆盖
- Review / QA:
  - review 和 QA 结果不能只留在聊天里
  - 必须进入 Harness 的 verification / review feedback 闭环

## 8. Handoff And Indexing

- `SESSION_SUMMARY.md` 移入 `.my-project/`
- `specs/<feature>/handoff.md` 改为按需生成
- 默认依赖：
  - `.harness/state.json`
  - 当前 `specs/<feature>/`
  - `.my-project/SESSION_SUMMARY.md`
- 提供 `.my-project/raw/` 项目索引体系：
  - `README.md`
  - `indexing.md`
  - `system.md`
  - `frontend.md`
  - `backend.md`
  - `archive/`
- 当项目结构、模块职责或重要入口变化时，必须同步更新索引

## 9. Acceptance Criteria

1. `init-my-project` 支持 `codex --v2` 与 `codex-full --v2`，且拒绝其它 profile 的 `--v2`
2. V1 的 `codex` / `codex-full` 导出行为保持不变
3. V2 导出后的根目录只包含 `AGENTS.md`、`.agents/`、`.harness/`、`.specify/`、`.my-project/`、`specs/`
4. V2 导出的 `.my-project/` 包含 durable 项目管理文件、脚本、workflow、docs、lessons 和 raw 索引
5. `.harness/state.json` 在 V2 中维护 analyze、review feedback、delta scope 与 tasks sync freshness 所需字段
6. `TASKS.jsonl` 只保存当前 feature 的活动工作集，并通过 Harness 从 `tasks.md` 派生
7. 当 `tasks.md` 变化但 `TASKS.jsonl` 未同步时，implement / reverify / closeout 会被 gate 阻断
8. `pending-review.md` 在 V2 中成为真正的 promotion pipeline，而不是占位文件
9. review feedback 有标准 intake，closeout 会阻断未处理的反馈与未完成的验证
10. `handoff.md` 仅在 session-check 判断需要时生成
