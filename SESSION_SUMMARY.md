# SESSION_SUMMARY.md

## 最后更新

- 2026-05-26

## 本次变更

- 已补充仓库 `.gitignore`：忽略 `dist/`、`.DS_Store`、根目录 `.opencode/`、根目录下载 zip 包，以及本地解压的 `sistine-starter-vibe-to-production-main*/` 参考目录。
- 已补强 Codex V2 自动执行与 subagent 调度规则：涉及 `specify / clarify / plan / tasks / analyze` 阶段时，主会话与 planner 必须显式调用对应 Speckit skill，不能把这些阶段退化成普通 plan 或 task list。
- 已同步更新 V2 的 `AGENTS.md`、autopilot workflow、autopilot skill、orchestrator/planner 角色章程、Codex V2 tooling guide，以及 `codex-v2` / `codex-full-v2` 导出后的 next steps。
- 已调整 Harness governance budget：`governance_target_tokens` 作为设计目标保留，不再阻断真实项目运行；只有超过 hard budget 才失败，避免长期项目的 `SESSION_SUMMARY.md` 正常增长后卡住 validation。
- 已将本轮 V2 脚手架更新同步到 `/Users/wonka/Documents/AI Workspace/3comma/daily-report-008` 与 `/Users/wonka/Documents/AI Workspace/3comma/daily-report`，并处理两处会阻塞 validation 的项目侧小问题。
- 已修复 Codex V2 `managed_block_hashes` 对 intake/staging 文件的误判：`.harness/intake/discovery.md`、`.harness/intake/review-feedback.md`、`.harness/pending-review.md` 现在不再参与 governance drift hash 校验，因此 discovery / review / promotion 正常写入后，`validate-governance` 仍能通过。
- 已修复 Codex bootstrap 新建会话脚本中的 prompt 引号缺陷：`init-files/adapters/codex/scripts/run-worker.sh` 与 `init-files/adapters/codex/scripts/run-cto-loop.sh` 现已转义 here-doc 里的 Markdown 反引号，避免 `bash` 在构造 prompt 时把文件名或命令片段当成命令替换执行。
- 已让 worker brief / CTO direction 的绝对路径在 prompt 中以字面量代码样式完整保留，因此项目路径或 brief 文件名包含空格时不再被拆断。
- 已将 vendored Spec Kit 的落库基线从 `0.8.4` 刷新到 `0.8.7`，并按上游增量更新 `codex` / `opencode` 两套预构建 scaffold。
- 已把 `speckit-implement` 中新增的 constitution 读取要求翻译回本地预构建文档，使 implementation 阶段会显式读取 `.specify/memory/constitution.md`。
- 已把 `speckit-tasks` 中新增的 `setup-tasks.sh --json` / `TASKS_TEMPLATE` 解析逻辑翻译回本地预构建文档，使任务生成阶段对齐上游模板解析流程。
- 已为 `init-files/adapters/codex/.specify/scripts/bash/` 与 `init-files/adapters/opencode/.specify/scripts/bash/` 新增官方 `setup-tasks.sh`，并将两套 `.specify` 的 `init-options.json`、`integration.json`、integration manifests、`workflow-registry.json` 刷新到 `0.8.7`。
- 已将 bootstrap 模板收敛为 Harness V2：默认 canonical 文档只保留 `AGENTS.md`、`PROJECT.md`、`DECISIONS.md`、`RUNBOOK.md`、`TASKS.jsonl`、`SESSION_SUMMARY.md`，并新增 `.harness/state.json`、`.harness/intake/discovery.md`、`.harness/pending-review.md`。
- 已从默认导出中移除旧的 `memory-bank/projectbrief.md`、`product-context.md`、`active-context.md`、`tech-context.md`、`decision-log.md`，只保留 `memory-bank/lessons-learned.md`。
- 已新增 `init-files/common/scripts/harness.py` 与 `init-files/common/scripts/validate-governance.sh`，用于 state sync、治理门禁、managed block hash 校验和自动 closeout。
- 已重写 common 的 `AGENTS.md`、`PROJECT.md`、`RUNBOOK.md`、`SESSION_SUMMARY.md`、`TASKS.jsonl`、`DECISIONS.md`、`workflows/discovery.md`、`workflows/plan-prep.md`、`workflows/autopilot.md`、`workflows/update-memory.md` 和 `docs/workflow/source-of-truth.md`，把语义切到 Harness V2。
- 已为 `opencode` 与 `codex` adapter 增加 `.specify/extensions/harness/`，并把 `before_specify / before_plan / before_tasks / before_implement` 与对应的 after hooks 接入自动门禁和自动同步。
- 已新增 profile 专属 `docs/tooling/opencode.md` 与 `docs/tooling/codex.md`，并确保 manifests 只导出当前 profile 对应的一份使用指南。
- 已更新 `README.md`、`init-my-project -h`、profiles、根目录 `AGENTS.md`、`PROJECT.md`、`DECISIONS.md`，让 profile 选择、Codex 显式导出要求、Harness V2 语义和迁移路径保持一致。
- 已新增 `docs/harness-v2-migration.md` 与 `scripts/audit-bootstrap-drift.sh`，首版只提供旧项目审计和迁移说明，不做自动改写。
- 已将 `garrytan/gstack` 的 `office-hours` skill 安装到 `~/.config/opencode/skills/office-hours`。
- 已将 bootstrap 模板从扁平 `init-files/` 迁移到 `init-files/common/`。
- 已新增 memory-bank 模板、可复用 workflows、workflow 文档、校验脚本占位、OpenCode command adapters、Codex skill adapters、profiles 与 manifests。
- 已将 `init-my-project` 重构为按 profile 导出的 exporter，并使用基于 manifest 的 `src` 到 `dest` 映射。
- 已更新 `init-my-project`，默认从内部仓库 clone 模板，并保留 `--local-source` 供开发使用。
- 已将可执行文件重命名为 `init-my-project`，并通过 `~/.local/bin/init-my-project` 安装。
- 已将目标路径设为必填第一个位置参数，profile 设为可选第二个位置参数且默认 `opencode`，并默认开启 Git 初始化。
- 已更新 `init-my-project -h`，让它先展示已验证的项目构建流程，再展示参数说明；每一步都标注用途与输出，且明确标记 Spec Kit 命令是外部 Spec Kit 命令。
- 已移除独立的初始化访谈步骤，并把有用问题合并到 `/discovery`。
- 已从生成模板和 manifests 中删除 `INIT_QUESTIONNAIRE.md`。
- 已将最新受支持的 Spec Kit scaffold 直接 vendored 到 `init-files/adapters/opencode/` 和 `init-files/adapters/codex/`，使受支持 profile 在导出时不再需要运行 `specify init`。
- 已把 `/speckit.constitution` 加入项目级初始化阶段，位于 `/office-hours` 或 `/discovery` 之前。
- 已新增 `docs/workflow/constitution-seed.md` 作为 `/speckit.constitution` 的导出默认输入。
- 已审查并加强生成的 OpenCode command wrappers 和 Codex skill wrappers，使每个命令都明确输入、动作和预期输出，而不只是指向 workflow 文件。
- 已将生成上下文模板中的空 `-` 占位替换为明确填写说明。
- 已重写生成的 `scripts/validate.sh` 和 `scripts/test.sh`，让它们执行有用的 bootstrap 校验和 test runner 检测，而不再输出无效占位消息。
- 已压缩高频生成文件：opencode 导出中的 `AGENTS.md` 现低于 1500 bytes，`workflows/autopilot.md` 为 814 bytes，`docs/workflow/constitution-seed.md` 为 1262 bytes。
- 已将核心模板和 workflows 本地化为简洁中文，同时保留命令名、文件名、路径和 workflow step 名称。
- 已将新的紧凑版 `AGENTS.md` 事实源优先级模型同步到 `docs/workflow/source-of-truth.md` 和 `workflows/autopilot.md`。
- 保留了 `workflows/lessons.md` 供按需使用，但有意不放入高频 `AGENTS.md`。
- 已新增 `workflows/plan-prep.md` 以及 OpenCode `/plan-prep` 与 Codex `plan-prep` adapters。
- 已在帮助流程、manifests 和校验检查中，把 `/plan-prep` 插入到 `/speckit.clarify` 与 `/speckit.plan` 之间。
- 已更新根目录 `AGENTS.md`，补充架构、导出 profile、workflow 事实源与生成项目边界规则。
- 已用当前 Spec Kit Codex 集成真实生成的 `.agents/skills` 结构替换过时的 Codex `.codex` 占位导出。
- 已修复 `~/.local/bin/init-my-project` 指向旧仓库路径的问题，并同步修复遗留的 `init-my-project.sh` 链接。
- 已将 `init-my-project` 的帮助信息、执行日志与错误提示本地化为中文。
- 已确认当前英文残留不是单点问题，主要来自两类导出内容：一类是 `common/` 模板中的少量英文占位；另一类是 vendored `.specify` 与 `.opencode` / `.agents` 内仍未完全中文化的文本模板。
- 已新增 `scripts/install-bundle.sh` 与 `scripts/package-bundle.sh`，把命令从 symlink 安装切换为 bundle copy-install / tarball 分发模式。
- 已让主脚本支持 `INIT_MY_PROJECT_BUNDLE_ROOT`，使系统安装后的命令默认使用随 bundle 部署的模板源。
- 已新增 `scripts/install-from-tarball.sh`，可在目标机上直接从 `tar.gz` 安装到系统 prefix。
- 已让 `scripts/package-bundle.sh` 在产包时同步输出 tarball 安装器到 `dist/`。
- 已新增根目录 `README.md`，说明仓库页面、推荐 clone 源、从仓库导出、从仓库安装，以及通过 tarball 一条命令安装的流程。

## 验证

- Passing: `git check-ignore -v .DS_Store 'sistine-starter-vibe-to-production-main(1).zip' sistine-starter-vibe-to-production-main .opencode dist`
- Passing: `git ls-files --others --exclude-standard` 无输出。
- Passing: `bash -n init-my-project`
- Passing: `python3 -m json.tool init-files/manifests/codex-v2.json` 和 `python3 -m json.tool init-files/manifests/codex-full-v2.json`
- Passing: `./init-my-project /tmp/init-my-project-codex-v2-speckit-rule-real codex --v2 --local-source . --no-git-init`
- Passing: `./init-my-project /tmp/init-my-project-codex-full-v2-speckit-rule-dry codex-full --v2 --local-source . --dry-run --no-git-init`
- Passing: 在真实导出的 Codex V2 项目中用 `rg` 确认 `AGENTS.md`、`.agents/skills/autopilot/SKILL.md`、`.my-project/workflows/autopilot.md`、`.my-project/docs/tooling/codex.md`、`.my-project/docs/roles/orchestrator.md` 都包含 Speckit skill 强制规则。
- Passing: `cd /tmp/init-my-project-codex-v2-speckit-rule-real && ./.my-project/scripts/validate.sh`
- Passing: `python3 -m py_compile init-files/common-v2/.my-project/scripts/harness.py init-files/common/scripts/harness.py`
- Passing: `cd /Users/wonka/Documents/AI Workspace/3comma/daily-report-008 && ./.my-project/scripts/validate.sh`
- Passing: `cd /Users/wonka/Documents/AI Workspace/3comma/daily-report && python3 .my-project/scripts/harness.py init && ./.my-project/scripts/validate.sh`
- Passing: `codex --v2` 导出真实回归已重新跑通：`discovery -> sync-spec -> ensure-spec -> sync-plan -> ensure-plan -> sync-tasks -> sync-analyze -> ensure-tasks -> closeout -> validate-governance` 全链路通过。
- Passing: `progress.md` 在 closeout 后会按最新完成度重写；在临时 V2 项目中把 `tasks.md` 全部勾选完成后，`progress.md` 与 `.my-project/SESSION_SUMMARY.md` 都正确切到 `closeout` / `ready` 状态。
- Passing: V2 关键阻断分支已验证：空 discovery、带 `NEEDS CLARIFICATION` 的 spec、缺 `Project Type` 的 plan、空 tasks、stale tasks、pending review feedback、pending promotion items、根目录遗留 `PROJECT.md` 都会被正确阻断。
- Passing: `codex-full --v2` 额外导出的 `.my-project/scripts/deploy-preview.sh` 已确认存在且保持可执行，同时默认只输出安全占位消息，不会做生产部署。
- Passing: `--dry-run` 会完整预览 117 个 `codex --v2` 导出文件；已存在目标文件在未传 `--force` 时会被跳过并保留用户内容。
- Passing: `bash -n init-files/adapters/codex/scripts/run-worker.sh init-files/adapters/codex/scripts/run-cto-loop.sh init-files/adapters/codex/scripts/run-worker-resume.sh init-files/adapters/codex/scripts/run-cto-resume.sh`
- Passing: 使用伪造 `codex` CLI 做端到端回归，`run-worker.sh` 与 `run-cto-loop.sh` 捕获到的实际 prompt 均保留了字面反引号，并完整包含带空格的 brief / direction 绝对路径。
- Passing: `bash -n init-files/adapters/codex/.specify/scripts/bash/setup-tasks.sh`
- Passing: `bash -n init-files/adapters/opencode/.specify/scripts/bash/setup-tasks.sh`
- Passing: `python3` 解析更新后的 Spec Kit metadata JSON（`init-options.json`、`integration.json`、integration manifests、`workflow-registry.json`）全部通过。
- Passing: `shasum -a 256 init-files/adapters/{codex,opencode}/.specify/scripts/bash/setup-tasks.sh`，两份新脚本均为 `e8d050c63c5afb664a8b671b0b0155513fb9cab0567b335e16b9eb035482aad2`。
- Passing: 新增的两份 `setup-tasks.sh` 与上游 `Spec Kit v0.8.7` 生成结果逐字一致。
- Passing: `python3 -m py_compile init-files/common/scripts/harness.py`
- Passing: `bash -n init-my-project`
- Passing: `./init-my-project /tmp/init-v2-opencode opencode --local-source . --no-git-init`
- Passing: `./init-my-project /tmp/init-v2-codex codex --local-source . --no-git-init`
- Passing: `./init-my-project /tmp/init-v2-opencode-full opencode-full --local-source . --no-git-init`
- Passing: `./init-my-project /tmp/init-v2-codex-full codex-full --local-source . --no-git-init`
- Passing: `./init-my-project /tmp/init-v2-minimal minimal --local-source . --no-git-init`
- Passing: `cd /tmp/init-v2-opencode && python3 scripts/harness.py init && ./scripts/validate.sh`
- Passing: `cd /tmp/init-v2-codex && python3 scripts/harness.py init && ./scripts/validate.sh`
- Passing: `cd /tmp/init-v2-minimal && python3 scripts/harness.py init && python3 scripts/harness.py validate-governance`
- Passing: `./scripts/audit-bootstrap-drift.sh /tmp/init-v2-opencode`
- Passing: `./init-my-project /tmp/init-v2-common common --local-source . --no-git-init && cd /tmp/init-v2-common && python3 scripts/harness.py init && ./scripts/validate.sh`
- Passing: `./scripts/install-bundle.sh --prefix /tmp/init-v2-bundle-prefix`
- Passing: `/tmp/init-v2-bundle-prefix/bin/init-my-project --help`
- Passing: `/tmp/init-v2-bundle-prefix/bin/init-my-project /tmp/init-v2-installed-default --no-git-init && cd /tmp/init-v2-installed-default && python3 scripts/harness.py init && ./scripts/validate.sh`
- Passing: `./scripts/package-bundle.sh --output /tmp/init-v2-dist/init-my-project-bundle.tar.gz`
- Passing: `/tmp/init-v2-dist/install-from-tarball.sh --prefix /tmp/init-v2-tar-prefix`
- Passing: `/tmp/init-v2-tar-prefix/bin/init-my-project --help`
- Passing: `/tmp/init-v2-tar-prefix/bin/init-my-project /tmp/init-v2-installed-codex codex --no-git-init && cd /tmp/init-v2-installed-codex && python3 scripts/harness.py init && ./scripts/validate.sh`
- Passing: `./scripts/audit-bootstrap-drift.sh /tmp/init-v2-installed-codex`
- Passing: 在 `/tmp/init-v2-opencode-state` 中手工喂入 accepted discovery + spec + plan + tasks 后，`ensure-discovery -> sync-spec -> ensure-spec -> sync-plan -> ensure-plan -> sync-tasks -> ensure-tasks -> closeout -> validate-governance` 正向链路跑通。
- Passing: 在 `/tmp/init-v2-opencode-gate` 中直接运行 `python3 scripts/harness.py ensure-discovery`，会因缺少 `Name/Purpose/Primary users/Outcome/In scope/Out of scope` 被硬阻断。
- Passing: 在 `/tmp/init-v2-opencode-state` 中故意手改 `PROJECT.md` managed block 后，`python3 scripts/harness.py validate-governance` 会报 drift 并失败。
- Passing: `bash -n init-my-project`
- Passing: `init-my-project /tmp/init-my-project-minimal-test minimal --dry-run --no-git-init`
- Passing: `init-my-project /tmp/init-my-project-opencode-test opencode --dry-run --no-git-init`
- Passing: `init-my-project /tmp/init-my-project-e2e codex-full --local-source . --no-git-init`
- Passing: `init-my-project /tmp/init-my-project-remote-mode-dry-run opencode-full --local-source . --dry-run`
- Passing: `init-my-project --help`
- Passing: `init-my-project /tmp/init-my-project-new-cli-default --local-source . --dry-run`
- Passing: `init-my-project /tmp/init-my-project-new-cli-real minimal --local-source .`
- Passing: `init-my-project . opencode --local-source . --dry-run --no-git-init`
- Passing: `bash -n init-my-project && init-my-project -h`
- Passing: `init-my-project /tmp/init-check-opencode opencode --local-source . --no-git-init && /tmp/init-check-opencode/scripts/validate.sh`
- Passing: `init-my-project /tmp/init-check-codex codex --local-source . --no-git-init && /tmp/init-check-codex/scripts/validate.sh`
- Passing: 生成的 opencode/codex 模板中不再包含 `INIT_QUESTIONNAIRE`、空的独立 `-` 占位，或旧的无效 validation/test 占位消息。
- Passing: 生成的 opencode 关键文件大小验证通过：`AGENTS.md` 1494 bytes，`docs/workflow/constitution-seed.md` 1262 bytes，`workflows/autopilot.md` 814 bytes。
- Passing: source-priority 同步后的最终 opencode/codex 导出验证通过。当前关键大小：`AGENTS.md` 1550 bytes，`workflows/autopilot.md` 1040 bytes，`docs/workflow/source-of-truth.md` 819 bytes。
- Passing: `opencode` 和 `codex` 导出的 `plan-prep` 集成验证通过，包括生成的 workflow/adapter 文件和 `init-my-project -h` 流程输出。
- Passing: `~/.local/bin/init-my-project --help`
- Passing: `./init-my-project /tmp/init-my-project-check-current opencode --local-source . --no-git-init`
- Passing: 已用导出结果扫描确认当前英文残留主要位于 `.specify` 与 `.opencode` / `.agents` 的 vendored 模板中。
- Passing: `./scripts/install-bundle.sh --prefix /tmp/init-my-project-prefix`
- Passing: `/tmp/init-my-project-prefix/bin/init-my-project --help`
- Passing: `/tmp/init-my-project-prefix/bin/init-my-project /tmp/init-my-project-bundle-test opencode --no-git-init && /tmp/init-my-project-bundle-test/scripts/validate.sh`
- Passing: `./scripts/package-bundle.sh --output /tmp/init-my-project-bundle.tar.gz`
- Passing: `/tmp/init-my-project-dist/install-from-tarball.sh --prefix /tmp/init-my-project-prefix-from-tarball`
- Passing: `/tmp/init-my-project-prefix-from-tarball/bin/init-my-project /tmp/init-my-project-tarball-test minimal --no-git-init`
- Passing: `git ls-remote 'ssh://wonka@mac-hulk:222/wonka/init-my-project.git' HEAD`
- Passing: `./init-my-project /tmp/init-my-project-readme-check opencode --repo 'ssh://wonka@mac-hulk:222/wonka/init-my-project.git' --ref main --dry-run --no-git-init`
- Failing: 暂无已知失败项。
- Not run: 未对每个 profile 都在独立目录执行完整导出。

## 当前状态

- 该仓库现已是通用项目基础生成器，而不再是扁平的仅 OpenCode bootstrap。
- 当前默认导出语义已从“建议型 scaffold”切到“少量 canonical 文档 + `.harness` 机器状态 + hook 驱动门禁”。
- 直接导出、bundle copy-install、tarball 安装，以及安装后的实际导出链路都已通过 Harness V2 验收。
- 旧的拼写错误可执行文件已被安装命令 `init-my-project` 取代。

## 未决问题

- 是否增加未来显式的 multi-tool profile。

## 下一步

- 把本次“抓上游 -> 对比官方基线 -> 仅翻译增量 -> 刷新 vendored scaffold”的流程提炼为仓库内可复用的 skill 或维护脚本。
- 用一个真实旧项目做一轮 Harness V2 手工迁移演练，确认 `docs/harness-v2-migration.md` 和 `scripts/audit-bootstrap-drift.sh` 已足够支撑升级。
- 继续清理 vendored scaffold 和 adapter 包中的英文用户可读文本，并补一轮所有 profile 的完整本地化验收。
- 视需要补一个 bundle 安装说明，覆盖其他服务器上的解压路径与 PATH 配置。

## 下次会话优先阅读文件

- `AGENTS.md`
- `PROJECT.md`
- `DECISIONS.md`
- `TASKS.jsonl`
- `SESSION_SUMMARY.md`
