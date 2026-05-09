# SESSION_SUMMARY.md

## 最后更新

- 2026-05-09

## 本次变更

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
- 旧的拼写错误可执行文件已被安装命令 `init-my-project` 取代。

## 未决问题

- 是否增加未来显式的 multi-tool profile。

## 下一步

- 继续清理 vendored scaffold 和 adapter 包中的英文用户可读文本，并补一轮所有 profile 的完整本地化验收。
- 视需要补一个 bundle 安装说明，覆盖其他服务器上的解压路径与 PATH 配置。

## 下次会话优先阅读文件

- `AGENTS.md`
- `PROJECT.md`
- `DECISIONS.md`
- `TASKS.jsonl`
- `SESSION_SUMMARY.md`
