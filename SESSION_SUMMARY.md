# SESSION_SUMMARY.md

## 最后更新

- 2026-05-28

## 本次变更

- 已处理 review 指出的必须修与应该修问题。
- `harness.py closeout` 已拆分为 `session-closeout` 与 `feature-closeout`，`closeout` 会根据 `.harness/state.json.current_feature` 自动分派。
- feature 阶段路径现在以 `.harness/state.json.current_feature` 为 canonical；Spec Kit 脚本结果只用于 sync 或一致性校验，避免多 feature 时写错目录。
- `init-files/common/AGENTS.md` 已改为工具中立；Codex/OpenCode 分别新增 profile 专属 `AGENTS.md`，承载 Speckit、skills、subagent 或 slash command 规则。
- `init-my-project` 已实现 manifest `extends` resolver；`codex-full` / `opencode-full` 只声明增量 deploy-preview 文件和增量 next step。
- governance validation 对保留的根目录 `PROJECT.md` / `DECISIONS.md` 等 legacy 文件改为 warning，不再与导出脚本的“保留已有文件”规则冲突。
- 新增 `harness.py run-hook <hook>`，并更新 Codex skills / OpenCode commands，使 mandatory Harness hook 直接运行对应 harness 命令，而不是只输出 `EXECUTE_COMMAND`。
- P3 已补：直接从仓库 checkout 运行 `./init-my-project` 时默认使用当前本地模板；安装后的系统命令仍默认使用 bundle。
- P3 已补：fresh export 自动运行 `harness.py init` 建立 managed block hashes；保留已有文件时跳过自动 init，并在 validation 中给 warning。
- 已按第一批审计意见补充：`.my-project/TASKS.jsonl` 只输出 active window，保留 manual 记录也有上限；完整任务继续以 `specs/<feature>/tasks.md` 为准。
- `validate-governance` 现在读取 `.harness/state.json.context_budget` 中的预算值，并对 DECISIONS/RUNBOOK/SESSION_SUMMARY/lessons 这类 durable 文件给 soft cap warning。
- checklist 规则已改为 active checklist + `checklists/archive/` / `Superseded: true`，implementation gate 只扫描 active checklist。
- Codex/OpenCode profile 已强调主会话只做轻量调度；完整 spec/plan/tasks、Speckit 长步骤和大范围 artifact 由 skill、command 或 subagent 读取执行。
- 已补充 Spec Kit 核心阶段串行规则：`specify -> clarify -> plan -> tasks -> analyze -> implement`，不得并行派发 plan/tasks/analyze/implement。
- Harness 新增 `ensure-analyze`，并强化 `sync-plan`、`sync-tasks`、`sync-analyze` 前序 gate；analyze blocked 会保留 pending conflicts，implement 前置 hook 会阻断。
- OpenCode 的 Speckit handoff 不再自动 `send: true`，tasks 也不再直接 handoff 到 implement，避免跳过 analyze。
- 默认导出 profile 已从 `opencode` 改为 `codex`；OpenCode 仍通过显式 `opencode` / `opencode-full` 保留。

## 验证

- Passing: `bash -n init-my-project scripts/audit-bootstrap-drift.sh scripts/install-bundle.sh scripts/package-bundle.sh scripts/install-from-tarball.sh`
- Passing: `python3 -m py_compile init-files/common/.my-project/scripts/harness.py`
- Passing: `python3 -m json.tool init-files/manifests/*.json`（逐个 manifest）
- Passing: fresh minimal 导出后直接运行 `python3 .my-project/scripts/harness.py closeout` 与 `validate-governance`
- Passing: 已有根目录 `PROJECT.md` / `DECISIONS.md` 的 common 导出，validate 只 warning 并通过
- Passing: feature closeout 使用 state 指向的 `001-active`，未误写排序靠后的 `999-wrong`
- Passing: `codex-full` 通过 manifest extends 导出 base + deploy-preview，并通过 `./.my-project/scripts/validate.sh`
- Passing: 六个 profile 导出回归：`minimal`、`common`、`opencode`、`codex`、`opencode-full`、`codex-full`
- Passing: codex / opencode 导出项目通过 `scripts/audit-bootstrap-drift.sh`
- Passing: bundle install 后用 installed `init-my-project` 导出 `opencode-full`，并通过 `./.my-project/scripts/validate.sh`
- Passing: 直接 checkout 运行 `./init-my-project <target> minimal --no-git-init` 显示 `模板来源：当前 checkout`，并自动生成非空 `managed_block_hashes`
- Passing: 保留已有 `.harness/state.json` 时跳过 auto init，`validate-governance` 输出未初始化 hash warning
- Passing: 六个 profile 再次导出回归，均确认 fresh export 后 `managed_block_hashes` 非空
- Passing: bundle install 后用 installed `init-my-project` 导出 `codex-full`，确认仍使用 `模板来源：已安装 bundle` 并通过 validate
- Passing: `git diff --check`
- Passing: wrapper skill token check，tracked Codex wrapper skills 均不超过 240 tokens
- Passing: TASKS active window 回归，15 个 open harness tasks 在窗口 7 + manual window 2 时输出 9 条 JSONL，state 记录 total/open/emitted/retained 元数据
- Passing: context budget 回归，`agents_max_lines=1` 会阻断 validation，`durable_soft_tokens=1` 只输出 durable soft warning 并通过
- Passing: 六个 profile 最新导出回归：`minimal`、`common`、`opencode`、`codex`、`opencode-full`、`codex-full`
- Passing: serial gate 回归，`sync-tasks` 在 plan gate 前失败，`before_analyze` 在 tasks gate 前失败，blocked analyze 会阻断 `before_implement`，passed analyze 会清空 conflicts 并打开 implement gate
- Passing: 六个 profile 串行规则更新后再次导出并通过 `validate-governance`
- Passing: 默认导出回归，`./init-my-project <target> --no-git-init` 导出 Codex profile，包含 `.agents/` 与 Codex tooling，不导出 `.opencode/`

## 当前状态

- canonical Harness 的 P1/P2/P3 review 问题和第一批上下文预算问题已修复。
- Speckit 长步骤本轮按用户判断不拆分、不纳入 wrapper budget；后续若真实项目出现成本问题再单独处理。

## 下次会话优先阅读文件

- `AGENTS.md`
- `DECISIONS.md`
- `TASKS.jsonl`
- `SESSION_SUMMARY.md`
- `init-files/common/.my-project/scripts/harness.py`
