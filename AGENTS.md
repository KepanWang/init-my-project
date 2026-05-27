# AGENTS.md

本仓库维护用于初始化 AI 协作项目的 bootstrap 文件。

## 目的

- 在 `init-files/` 下维护可复用的项目初始化文件集合。
- 保持根目录说明与 bootstrap `AGENTS.md` 模板同步；模板看 `init-files/common/AGENTS.md`。
- 提供脚本，把这些 bootstrap 文件导出到任意目标项目目录。

## 工作规则

- 优先做小而直接的修改，不做大范围重构。
- 修改 agent 规则时，同时更新根目录 `AGENTS.md` 与 `init-files/common/AGENTS.md`。
- 把 `init-files/` 视为项目模板，而不是项目运行态数据。
- 保留目标项目中的用户修改；除非显式传入 `--force`，导出脚本不得覆盖已有文件。

## 模板架构

- 将 `init-files/common/` 视为完整 Harness 法则层与 `.my-project` durable facts 模板来源。
- 将 `init-files/adapters/<tool>/` 视为围绕共享 workflow 的轻量工具适配层。
- 将 `init-files/adapters/codex/` 视为 Codex 专用适配层；它围绕 Harness + Speckit + 内建 subagent 协作模型导出文件。
- Codex 自动执行或调度 subagent 时，凡涉及 `specify / clarify / plan / tasks / analyze` 阶段，必须显式走对应 Speckit skill，而不是泛化成普通的 plan 或 task list。
- Codex 主会话默认是 CEO/orchestrator；产品、架构、客户体验、工程、测试、review 等具体工作优先交给对应 subagent。
- Codex 主会话只读取轻量治理入口、必要片段和 subagent 返回摘要；完整 spec/plan/tasks 或 Speckit 长步骤由对应 skill/subagent 读取和执行。
- Speckit 核心阶段必须串行执行：`specify -> clarify -> plan -> tasks -> analyze -> implement`；不得并行派发 plan/tasks/analyze/implement。
- analyze 若发现 CRITICAL/HIGH 或大量结构性问题，必须交给 planner/对应 subagent 修正后重新 analyze，直到通过后才进入 implement。
- 创建或修改项目内 skill 时，必须补充触发测试思路；测试优先由 subagent 或独立会话执行，避免主流程长期持有测试上下文。
- `init-files/common/AGENTS.md` 只承载工具中立的共享项目规则、事实源与停止条件，不承载固定角色人格。
- 需要 Speckit、subagent、slash command 或其他工具专属规则时，放入 profile 专属 `init-files/adapters/<tool>/AGENTS.md` 或 tooling guide。
- 若某个 profile 需要多角色协作，把角色职责写到 profile 导出的 `.my-project/docs/roles/*.md` 中，而不是混写进共享 `AGENTS.md`。
- 不要在各 adapter 中复制完整 workflow 逻辑。应先更新 `common/.my-project/workflows/`，再仅在工具接口确有需要时调整 adapter。
- 对受支持 profile，若 Spec Kit 脚手架是有意作为静态 bootstrap 内容导出的，可放在 `init-files/adapters/<tool>/` 下。
- 初始导出中不要包含 `specs/<feature>/` 目录。feature spec 应在真实需求出现后再创建。

## 导出 Profiles

- 导出行为由显式 profile 与 manifest 控制，例如 `minimal`、`common`、`opencode`、`codex` 及其 full 变体。
- manifest 支持 `extends`；full profile 应只声明增量文件和增量 next steps，不复制完整 base manifest。
- 生成后的目标项目只应获得与所选 profile 相关的文件。
- 除非所选 profile 明确要求，否则不要默认生成多 agent 工具文件。
- 除非显式传入 `--force`，否则保留目标项目已有文件。
- 保持 `--dry-run` 可用，让用户能在真正修改目标项目之前预览复制结果。

## Workflow 事实源

- 可复用的流程定义统一放在 `init-files/common/.my-project/workflows/`。
- `init-files/adapters/` 下的工具专属命令文件应调用、引用或概述这些 workflow，而不是各自重复定义。
- workflow 行为变化时，先更新 common workflow，再按需更新 adapter wrapper。

## 生成项目边界

- 不要把仅用于维护本仓库的文件复制进生成项目，除非某个 profile 明确包含它们。
- 不要把原始对话记录、本地浏览器导出或项目专属分析笔记放进 `init-files/`。
- 不要在 common 模板中硬编码业务专属假设。

## Harness Workflow

- 在目标项目中，若存在 `.my-project/PROJECT.md`、`.my-project/DECISIONS.md`、`.my-project/TASKS.jsonl`、`.my-project/SESSION_SUMMARY.md`，先读取它们。
- 在正式写 spec 前，先用 `/discovery` 澄清新项目上下文或模糊需求，并写入 `.harness/intake/discovery.md`。
- 把可长期复用的项目上下文写入 `.my-project/` durable facts，而不是依赖聊天历史。
- 工作推进时保持任务状态最新；`specs/<feature>/tasks.md` 是 canonical source，`.my-project/TASKS.jsonl` 只保留 active window 派生活动工作集。
- 每次有意义的工作会话结束时，更新 `.my-project/SESSION_SUMMARY.md`，并完成 harness closeout；无 current feature 走 session closeout，有 current feature 走 feature closeout。
- 当新的操作规则成为稳定项目知识时，写入 `AGENTS.md` 或 `RUNBOOK.md`。
- 当调研、排障、实现或复盘形成了可反复复用的项目经验时，先写入 `.my-project/memory/lessons-learned.md`。若当前 profile 支持项目内 skill，再同步创建或更新一个本地 skill 记录这份经验。
- `.my-project/DECISIONS.md`、`.my-project/RUNBOOK.md`、`.my-project/memory/lessons-learned.md` 等 durable 文件应保留索引和最近有效条目，旧细节归档或移入 feature retrospective / project skill。
- 不要把项目专属经验、个人偏好或一次性 workflow 直接提升进 common 模板；先放入 lessons、pending review 或项目内 skill，确认可复用后再考虑上升。

## 会话收尾 Workflow

- 每次有意义的工作会话结束时，更新 `.my-project/SESSION_SUMMARY.md` 或本仓库根目录 `SESSION_SUMMARY.md`。
- 会话结束前，把任务状态变更反映到 `.my-project/TASKS.jsonl` 或本仓库根目录 `TASKS.jsonl`。
- 把长期有效的设计选择写入 `.my-project/DECISIONS.md` 或本仓库根目录 `DECISIONS.md`。
- 把可复用的运维知识写入 `.my-project/RUNBOOK.md` 或本仓库根目录 `RUNBOOK.md`。
- 若本轮产出了项目内可复用的方法、避坑或命令序列，优先更新已有项目内 skill；只有没有合适落点时才新建 skill。
- 只有长期有效的 workflow 约束才提升到 `AGENTS.md`。
- 跨项目经验候选应流入 experience candidate 层，而不是自动修改 bootstrap 模板。

## 代码风格

- 在可行时使用可移植 shell；本仓库的导出脚本以 `bash` 为目标。
- 模板要保持显式、可读；如果静态文件足够，就不要引入花哨的生成逻辑。
- 导出的角色章程、派工单模板、启动提示词与其他面向人的默认文案应使用中文；只有命令、路径、协议字段或外部接口明确要求时才保留英文。
- 除非已有文件明确需要其他字符集，否则使用 ASCII。

## Guardrails

- 不要在 `init-files/` 中存放 secret、机器本地 token 或环境专属凭证。
- 不要让 bootstrap 脚本默认带有破坏性行为。
- 不要加入会降低模板复用性的项目专属假设。
- 不要把聊天上下文当作持续工作的唯一事实源。

## 常用命令

- 预览仓库状态：`git status --short --branch`
- 查看模板：`ls init-files`
- 本机复制安装：`./scripts/install-bundle.sh`
- 构建分发包：`./scripts/package-bundle.sh`
- 从 tarball 安装：`./dist/install-from-tarball.sh`
- 预览导出：`init-my-project /path/to/target opencode --dry-run --no-git-init`
- 导出默认 OpenCode 模板：`init-my-project /path/to/target`
- 预览 Codex 导出：`init-my-project /path/to/target codex --dry-run --no-git-init`
- 导出最小模板：`init-my-project /path/to/target minimal`
- 导出时强制覆盖：`init-my-project /path/to/target opencode --force`

## 文件地图

- `init-files/common/AGENTS.md`：工具中立的 bootstrap agent 运行规则。
- `init-files/common/.harness/`：运行时控制面、accepted discovery intake、review feedback intake 和 pending review 队列。
- `init-files/common/.my-project/`：durable 项目资料、goals、workflow、docs、scripts 与 raw 索引模板。
- `init-files/common/.my-project/workflows/`：可复用 workflow 的事实源。
- `init-files/common/.my-project/docs/workflow/`：会导出到目标项目的 workflow 文档。
- `init-files/adapters/opencode/`：围绕共享 workflow 的 OpenCode 命令适配层。
- `init-files/adapters/codex/`：Codex skills、Harness hooks、角色章程、tooling 文档与 vendored Spec Kit 脚手架。
- `init-files/adapters/<tool>/AGENTS.md`：profile 专属 agent 运行规则，会导出到目标项目根目录。
- `init-files/adapters/codex/.agents/skills/experience-capture/`：把项目经验提升为本地 Codex skill 的入口。
- `init-files/adapters/codex/docs/roles/`：Codex 项目中的角色章程。
- `init-files/adapters/*/docs/tooling/*.md`：按 profile 导出到 `.my-project/docs/tooling/` 的 IDE 使用指南。
- `init-files/manifests/`：适合脚本处理的源到目标复制清单。
- `init-files/profiles/`：面向人的 profile 描述文件。
- `init-files/experience/`：跨项目经验提炼候选层。
- `docs/harness-migration.md`：旧项目迁移与审计说明。
- `init-files/scripts/harvest-experience.py`：供 LM Studio 使用的定时经验提取框架。
- `init-files/prompts/experience-harvest-system.md`：经验提取脚本使用的 system prompt。
- `scripts/audit-bootstrap-drift.sh`：审计现有项目与 Harness 模板的偏差。
- `init-my-project`：把选定 bootstrap profile 导出到目标目录；支持使用已安装 bundle 或远程模板仓库作为来源。
- `scripts/install-bundle.sh`：把当前仓库复制安装到系统 prefix，而不是软链接到当前工作目录。
- `scripts/package-bundle.sh`：生成可分发到其他服务器的 bundle tar.gz。
- `scripts/install-from-tarball.sh`：从 bundle tar.gz 安装到系统 prefix；若与 tarball 同目录，可直接用默认文件名安装。
