# DECISIONS.md

在此记录长期有效的仓库决策。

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
