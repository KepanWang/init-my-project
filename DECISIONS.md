# DECISIONS.md

在此记录长期有效的仓库决策。

## 2026-05-28: 默认导出 profile 改为 Codex

- Status: accepted
- Context: 当前 canonical 框架围绕 Codex 主会话、内建 subagent、skills 与 Harness/Speckit 串行 gate 展开；OpenCode 仍受支持，但不再是默认工作入口。
- Decision: `init-my-project <target>` 默认导出 `codex` profile；OpenCode 通过显式 `opencode` / `opencode-full` 保留。
- Rationale: 默认值应匹配主要使用工具和主会话调度模型，减少每次启动新项目时都要手动指定 `codex` 的成本。
- Consequences: CLI help、README、AGENTS 常用命令与迁移说明同步更新；旧历史决策中关于当时 opencode 默认值的记录保留为历史。

## 2026-05-28: Spec Kit 阶段串行化并以 analyze 作为 implement 前置门

- Status: accepted
- Context: 主会话若把 plan、tasks、analyze、implement 同时派发给 subagent，后续阶段会读不到前序产物或跳过分析反馈，导致 tasks 信息不足、analyze 未充分闭环就进入实现。
- Decision: Spec Kit 核心链路强制串行：`specify -> clarify -> plan -> tasks -> analyze -> implement`。Harness 增加 `ensure-analyze` gate，并让 `sync-plan`、`sync-tasks`、`sync-analyze` 校验前序 gate；OpenCode 自动 handoff 不再 `send: true`，tasks 不再直接 handoff 到 implement。
- Rationale: plan/tasks/analyze 是数据依赖链，不是可并行拆分的独立任务。只有 analyze passed 且 pending conflicts 清空时，implementation 才有足够可靠的输入。
- Consequences: analyze blocked 时必须回到 planner 或对应 subagent 修正 spec/plan/tasks，重新同步并 rerun analyze，直到没有 CRITICAL/HIGH 或大量结构性问题后才能 implement。

## 2026-05-28: 窗口化任务与主会话轻量调度

- Status: accepted
- Context: review 指出 `.my-project/TASKS.jsonl` 可能膨胀成默认上下文热点，durable 文件缺少软预算，`context_budget` 配置未实际参与 validation；用户同时确认 Speckit 长步骤本身不需要拆分，但主会话不应吞掉大部头步骤文件。
- Decision: `TASKS.jsonl` 改为 active window 派生活动集，完整任务继续以 `specs/<feature>/tasks.md` 为准；治理预算从 `.harness/state.json.context_budget` 读取；DECISIONS/RUNBOOK/SESSION_SUMMARY/lessons 增加 soft cap warning 与“索引 + 最近有效条目 + 归档”规则；Codex/OpenCode profile 明确主会话只做调度，完整 artifact 由 skill、command 或 subagent 执行。
- Rationale: 这样能在默认读集膨胀前控制入口大小，同时保留完整事实源和长期历史，不把 Speckit 每轮一次的步骤文件错误纳入 wrapper budget。
- Consequences: checklist 也改为 active/superseded/archive 模式；review/QA/implementation gate 默认只扫描 active checklist。

## 2026-05-27: 以 Harness canonical 模板取代旧双轨

- Status: accepted
- Context: 新一代 `.harness` + `.my-project` 框架已成为实际使用中的主框架；继续维护双轨 source tree、profile 和额外选择参数会让文档和导出结果产生重复心智负担。
- Decision: 将 `.harness` + `.my-project` + Speckit + Codex subagent 协作模型提升为默认 canonical 模板；`codex` / `codex-full` 直接导出该框架，不再需要额外版本参数或独立 manifest。
- Rationale: 单一主线更易维护，也让后续 goal、skill testing、reviewer 和多角色 subagent 体系可以直接落在同一套 durable facts 上。
- Alternatives considered: 保留双轨并只调整默认导出，或继续让用户通过额外参数显式选择。
- Consequences: manifests、profiles、CLI help、README、root AGENTS 和 adapter docs 必须收敛到单一命名；旧项目迁移仍通过 audit 文档和脚本辅助，而不是自动覆盖用户项目。

## 2026-05-28: 本地 checkout 优先导出并安全初始化 managed block hashes

- Status: accepted
- Context: 开发者在仓库内直接运行 `./init-my-project` 时，若默认 clone 远端，会误以为正在验证本地改动；同时 fresh export 的 `managed_block_hashes` 为空，会让漂移保护直到手动 init 后才生效。
- Decision: 模板来源优先级改为：显式 `--local-source` / `--repo` / `--ref` > 已安装 bundle > 当前 checkout > 默认远端 clone。fresh export 在没有跳过文件时自动运行 `python3 .my-project/scripts/harness.py init`；若导出保留了已有文件，则跳过自动 init，并在 validation 中提示手动审阅后再 init。
- Rationale: 这样让开发验证符合直觉，同时避免把已有项目的未审阅文件误登记为受控基线。
- Consequences: bundle 安装路径仍优先使用 bundle；开发路径直接使用当前 checkout。validation 对空 `managed_block_hashes` 给 warning，而不是 blocker。

## 2026-05-27: Closeout、AGENTS 与 feature 状态以 profile 和 Harness state 为准

- Status: accepted
- Context: 新框架成为 canonical 后，fresh 项目、minimal/common profile 和多 feature 项目暴露出三类风险：无 feature 时 closeout 不可运行；common AGENTS 泄漏 Codex/Speckit 专属规则；feature 路径解析可能被 Spec Kit 脚本或目录排序带偏。
- Decision: `harness.py closeout` 拆为 session closeout 与 feature closeout，并由 `current_feature` 自动分派；`init-files/common/AGENTS.md` 保持工具中立，Codex/OpenCode 使用 profile 专属 AGENTS；feature 路径在 feature 阶段以 `.harness/state.json.current_feature` 为 canonical，Spec Kit 结果只用于 sync 或一致性校验。
- Rationale: fresh bootstrap、治理文档修改和非 feature 小改动都需要合法收尾路径；minimal/common 不应导出无法执行的 skill/command 规则；多 feature 或迁移项目必须避免写错 feature 目录。
- Consequences: full manifest 改为通过 `extends` 声明增量；legacy 根目录治理文件在 validation 中降级为 warning；Harness hooks 增加可执行 runner，避免 mandatory hook 只停留在提示词层。

## 2026-05-27: 引入 goal、skill testing、reviewer 与业务角色层

- Status: accepted
- Context: Harness 已能治理 discovery/spec/plan/tasks/implement，但目标设定、skill 行为验证、独立 review、产品/架构/客户视角角色还不够清晰。
- Decision: 模板新增 goal-setting workflow 与 `.my-project/goals/`，新增 using-harness / goal-setting / skill-development skills，明确 reviewer subagent，并补充 CEO、product-manager、cto、customer-manager、engineer、tester、reviewer 等角色章程。
- Rationale: 主会话应长期保持 CEO/orchestrator 方向感，具体判断和验证交给 subagent；skill 更新应通过 subagent/独立会话测试触发行为，减少主流程上下文污染。
- Consequences: 后续框架更新必须说明在哪个环节生效、如何进入 durable facts，以及会影响哪些后续 workflow。

## 2026-05-09: Spec Kit 刷新以最新稳定 release 为落库基线，并只翻译上游增量

- Status: accepted
- Context: 仓库需要持续跟进线上 Spec Kit 文档与 scaffold 变化，但直接把 vendored 内容绑定到 `main` 会把模板落到 `0.8.8.dev0` 这类未发布版本；同时，本仓库对 vendored 文档做了中文化，若每次全量重译，维护成本高且容易引入额外漂移。
- Decision: 刷新 Spec Kit 时，先用上游 `main` 侦测是否有新变化，再以最新正式 release 的 `specify init` 产物作为实际落库基线；本地中文化只覆盖上游新增或改动的段落，不主动重写未变化的 vendored 文档。
- Rationale: 这样既能及时发现 upstream drift，又能让导出结果保持可复现、稳定和易于审计；增量翻译也更适合降低维护成本与 token 消耗。
- Alternatives considered: 直接跟随 `main` 落库，或每次基于最新 release 对全部 vendored 文档做全量重译。
- Consequences: 每次刷新都应记录“侦测基线”和“落库基线”，并同步更新 adapter 文档、共享脚本与 `.specify` 元数据；若 upstream 只改内部实现而未改用户可读文档，可只刷新脚本和 metadata。
- Follow-up: 把“抓取 upstream、生成 scaffold、做官方基线 diff、映射到中文文档并更新元数据”的步骤提炼为仓库内 skill 或维护脚本。

## 2026-05-09: 收敛为 Harness canonical 文档与机器状态

- Status: accepted
- Context: 真实项目使用表明，旧的 `memory-bank/projectbrief.md`、`product-context.md`、`active-context.md`、`tech-context.md`、`decision-log.md` 很难持续维护，且容易与 `PROJECT.md`、`SESSION_SUMMARY.md`、`DECISIONS.md` 产生重复和漂移。
- Decision: 新模板默认只在根目录保留 `AGENTS.md`，项目资料收敛到 `.my-project/PROJECT.md`、`.my-project/DECISIONS.md`、`.my-project/RUNBOOK.md`、`.my-project/TASKS.jsonl`、`.my-project/SESSION_SUMMARY.md`，并引入 `.harness/state.json`、`.harness/intake/discovery.md`、`.harness/intake/review-feedback.md`、`.harness/pending-review.md` 作为机器状态和门禁入口。lessons 默认位于 `.my-project/memory/lessons-learned.md`。
- Rationale: 这样可以减少文档冲突，把 durable facts 收敛到少量主档，并让 hooks 与治理脚本拥有清晰、可验证的写入目标。
- Alternatives considered: 保留完整 memory-bank 并依赖人工维护，或继续把中间状态留在聊天历史中。
- Consequences: manifests、README、CLI help、workflow wrappers、adapter hooks 和治理脚本都必须同步更新；旧项目首版只提供审计和迁移说明，不自动改写。
- Follow-up: 为 opencode/codex profile 导出 profile 专属 tooling guide，并提供 `scripts/audit-bootstrap-drift.sh` 与 `docs/harness-migration.md`。

## 2026-04-29: 使用 `init-my-project` 作为安装命令

- Status: accepted
- Context: 预期用法是在多台内部服务器上运行一个简单命令，常见形式是 `init-my-project .`。
- Decision: 将可执行文件重命名为 `init-my-project`，通过 `~/.local/bin/init-my-project` 安装，要求第一个位置参数是目标路径，第二个位置参数默认 profile 为 `opencode`，并默认执行 Git 初始化。
- Rationale: 这样更适合在服务器上重复使用，同时保留 Git 可选性，并直接从模板仓库导出工具 scaffold。
- Alternatives considered: 保留 shell 扩展名并要求用 `bash` 运行，或把所有配置都保留为具名 flags。
- Consequences: 脚本帮助和文档应统一使用 `init-my-project <target> [profile] [options]`。
- Follow-up: 安装流程应提供真正的 bundle copy-install，而不是依赖指向仓库工作目录的 link。

## 2026-04-29: 优先使用仓库作为 bootstrap 来源

- Status: accepted
- Context: bootstrap 脚本需要在多台内部服务器上运行，依赖脚本当前目录并不稳妥。
- Decision: 默认让 `init-my-project` clone `ssh://wonka@mac-hulk:222/wonka/init-my-project.git` 的 `main`，同时保留 `--local-source` 供开发和测试使用。
- Rationale: 以仓库为源可让脚本在内部服务器间更便携，也能让各服务器对齐到同一模板源。
- Alternatives considered: 要求用户在每台服务器手动 clone 本仓库，或把所有模板都嵌入脚本。
- Consequences: 若未提供 `--local-source`，运行脚本的服务器需要 Git 和访问内部仓库的网络能力。
- Follow-up: 脚本提交并 push 后，可考虑补充一条单行 bootstrap 命令文档。

## 2026-05-09: 系统安装改为 bundle copy-install

- Status: accepted
- Context: 软链接 `~/.local/bin/init-my-project -> <repo>/init-my-project` 会把系统命令绑定到某个工作目录，一旦仓库路径变化、目录不存在，或需要把命令部署到其他服务器，就会失效。
- Decision: 增加 bundle 安装和打包流程，把 `init-my-project` 脚本与 `init-files/` 一起复制到系统 prefix；系统 PATH 中的命令通过已安装 bundle 运行，而不是映射回当前仓库目录。
- Rationale: 复制安装后的命令对本地仓库路径无依赖，更适合跨服务器分发，也允许在没有源码 checkout 的机器上直接运行。
- Alternatives considered: 继续使用软链接，或把全部模板内嵌进单一脚本文件。
- Consequences: 安装产物需要同时包含 `bin/` wrapper 与 `share/init-my-project/` bundle；主脚本需要支持通过环境变量读取已安装 bundle 作为默认模板源。
- Follow-up: 保持 `scripts/install-bundle.sh`、`scripts/package-bundle.sh` 和 `scripts/install-from-tarball.sh` 可用，并用它们替换现有的 symlink 安装方式。

## 2026-04-29: 直接导出 vendored Spec Kit scaffold，而不是运行 `specify init`

- Status: accepted
- Context: 对受支持的 `opencode` 和 `codex` profile，`specify init` 只会安装确定性的 scaffold 文件，因此每次导出都重跑没有必要，还会拖慢 bootstrap。
- Decision: 将生成后的 `.specify` 和工具集成 scaffold vendored 到 `init-files/adapters/` 下，从 `init-my-project` 中移除 `--specify-init` 和 `--specify-command`，并直接导出这些文件。
- Rationale: 直接导出文件更快、确定性更强、离线更友好，也能让受支持 profile 的输出保持在已验证的结构上。
- Alternatives considered: 保留运行时 `specify init`，或只 vendor `.specify` 再手动重建集成文件。
- Consequences: Spec Kit 升级时，需要在本仓库刷新受支持的集成；`codex` 现在导出 `.agents/skills`，不再使用旧的 `.codex` 占位布局。
- Follow-up: 每次升级受支持的 Spec Kit 版本时，同步刷新 vendored 的 `opencode` 和 `codex` scaffold。

## 2026-04-29: 使用分层模板架构

- Status: accepted
- Context: 仓库之前导出的是扁平的 `init-files/` 目录，导致 common workflows、工具适配层和 profile 专属导出难以分离。
- Decision: 使用 `init-files/common/` 作为可复用项目规则和 workflow 的来源，`init-files/adapters/<tool>/` 作为轻量 wrapper，`init-files/manifests/` 作为导出复制映射。
- Rationale: 这样可把可复用行为集中在一处，同时让 OpenCode、Codex 和未来适配层保持小且按 profile 划分。
- Alternatives considered: 继续递归复制整个 `init-files/`，或在每个工具适配层中重复完整 workflow 说明。
- Consequences: 导出脚本必须读取 manifest 并把 source 映射到目标路径。模板变更应先从 `common/` 开始，再更新 adapter。
- Follow-up: 只有在用户明确需要时，再考虑增加 multi-tool profile。
