# PROJECT.md

## 初始化状态

- 状态: complete
- 最后更新: 2026-05-09
- 初始化者: OpenCode

## 项目摘要

- 名称: init-my-project
- 目的: 维护可复用 bootstrap 文件和导出脚本，用于初始化带 Harness 状态机的 AI 协作开发项目。
- 主要用户: 使用 OpenCode、Codex 或相关 AI 编程工具，并希望直接导出 scaffold 而不重复运行 `specify init` 的开发者。
- 主要产出: 按 profile 生成安全的 `AGENTS.md`、`.harness`、`.my-project` durable facts、vendored scaffold、角色章程和单一 IDE 使用指南，默认不覆盖用户已有工作。

## 范围

### 范围内

- 可复用的 canonical 文档模板与 `.harness` 状态模板。
- 跨 agent 的 workflow 定义。
- 轻量工具适配层。
- 基于 profile 和 manifest 的导出。
- 安全的 dry-run 与非破坏性导出行为。

### 范围外

- 初始导出中的 feature spec。
- common 模板中的项目专属业务假设。
- 外部工具自动安装。
- production 部署自动化。

## 技术栈

- 语言/运行时: bash shell script，加静态 Markdown、JSON、YAML 模板。
- Frameworks: 无。
- Database/storage: 无。
- Package manager: 无。
- External services: 无需依赖。

## 仓库结构

- `init-files/common/`: 可复用项目规则、`.harness`、`.my-project` durable facts、goals、workflows、文档与脚本。
- `init-files/common/.harness/`: accepted discovery intake、review feedback intake、pending review 与 state 模板。
- `init-files/common/.my-project/docs/workflow/constitution-seed.md`: 生成项目中 `/speckit.constitution` 的默认输入。
- `init-files/adapters/`: 工具专属 wrapper 与 vendored scaffold。
- `init-files/adapters/*/docs/tooling/`: profile 专属使用指南，导出到 `.my-project/docs/tooling/`，只导出当前 profile 对应的一份。
- `init-files/manifests/`: 便于脚本处理的复制清单。
- `init-files/profiles/`: 面向人的 profile 描述文件。
- `README.md`: 面向使用者的仓库入口说明，包含仓库导出、bundle 安装与 tarball 安装方式。
- `init-my-project`: 感知 profile 的导出命令。
- `scripts/install-bundle.sh`: 把命令和模板复制安装到系统 prefix。
- `scripts/package-bundle.sh`: 生成可分发 bundle 包。
- `scripts/install-from-tarball.sh`: 从已打包的 tar.gz 解压并安装到系统 prefix。

## 常用命令

- Install: `./scripts/install-bundle.sh`
- Tarball install: `./dist/install-from-tarball.sh`
- Run locally: `./init-my-project --help`
- Test: `bash -n init-my-project && ./init-my-project /tmp/init-my-project-test opencode --local-source . --dry-run --no-git-init`
- Lint: 未配置。
- Format: 未配置。
- Build: `./scripts/package-bundle.sh`
- Validate all: `bash -n init-my-project && ./scripts/package-bundle.sh && ./dist/install-from-tarball.sh --prefix /tmp/init-my-project-prefix && /tmp/init-my-project-prefix/bin/init-my-project /tmp/init-my-project-test opencode --no-git-init`

## 约束

- 除非显式传入 `--force`，否则保留目标项目文件。
- `init-my-project` 要求第一个位置参数为目标路径；当前目录使用 `.`。
- 第二个位置参数为 profile，默认 `opencode`。
- Codex 环境不会自动切换 profile；用户必须显式选择 `codex` 或 `codex-full`。
- 默认执行 Git 初始化；Spec Kit scaffold 从 vendored profile 模板直接导出。
- 导出后的 durable project facts 默认收敛到 `AGENTS.md`、`.harness/state.json` 和 `.my-project/` 下的 project facts。
- 复制安装后的系统命令应优先使用随 bundle 一起部署的 `init-files/`，而不是依赖当前仓库路径。
- tarball 分发场景下，应同时提供 bundle 包和与之同目录的 `install-from-tarball.sh`，以支持目标机单命令安装。
- common workflows 保持工具中立。
- 初始导出不包含生成后的 feature 状态。
- 默认模板源为内部 Git 仓库 `ssh://wonka@mac-hulk:222/wonka/init-my-project.git` 的 `main` 分支。
- 除非文件已有明确理由，否则模板使用 ASCII。

## 未决问题

- 是否为明确需要一次导出多个工具适配层的用户增加未来 `multi` profile。
- 导出模板中的用户可读文本尚未完全中文化，尤其是 vendored `.specify` 与 adapter 命令/skill 文件仍有较多英文残留。
