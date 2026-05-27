# init-my-project

用于初始化 AI 协作项目的 bootstrap 仓库。

仓库页面：
- `http://mac-hulk:8222/wonka/init-my-project`

推荐 clone 源：
- `ssh://wonka@mac-hulk:222/wonka/init-my-project.git`

如果目标机器已经配置了 HTTP 凭据，也可以改用：
- `http://mac-hulk:8222/wonka/init-my-project.git`

## 这个仓库现在可以做什么

你可以把它当成统一分发入口，支持两类使用方式：

1. 从仓库内容直接导出项目模板
2. 从仓库提供的安装文件安装 `init-my-project` 系统命令

## Harness 导出结果

模板默认导出的是一套状态机式 harness，而不只是文档脚手架：

- canonical 项目资料统一放在 `.my-project/`，根目录只保留高频入口 `AGENTS.md`
- 机器状态统一写入 `.harness/state.json`
- accepted discovery 统一写入 `.harness/intake/discovery.md`
- active goal 写入 `.my-project/goals/active.md`，历史目标写入 `.my-project/goals/history.md`
- lessons 默认位于 `.my-project/memory/lessons-learned.md`
- `.my-project/scripts/harness.py` 和 `.my-project/scripts/validate-governance.sh` 负责 state sync、治理门禁和 closeout 校验；无 current feature 时 closeout 走 session 收尾，有 current feature 时走 feature 收尾
- fresh export 会自动运行 `python3 .my-project/scripts/harness.py init` 建立 managed block hashes；若保留了已有文件，则只提示手动审阅后再 init
- profile 专属 IDE 使用指南只导出一份，并放在 `.my-project/docs/tooling/`

## 命令与 Profile

主命令的调用方式保持不变：

```bash
init-my-project <target> [profile] [options]
```

规则：
- 第一个位置参数是目标目录，必填。
- 第二个位置参数是 profile，可选，默认 `opencode`。
- 常用 profile：`minimal`、`common`、`opencode`、`codex`、`opencode-full`、`codex-full`。
- 如果你的实际工作环境是 Codex App 或 Codex CLI，必须显式使用 `codex` 或 `codex-full`；默认 profile 不会自动切换。
- 旧的额外版本选择参数已不再需要；现在 `codex` / `codex-full` 直接导出 canonical 框架。
- bundle 安装只改变安装方式，不改变 profile 选择方式。

常用选项：
- `--dry-run`：只预览，不落盘。
- `--force`：覆盖已存在文件。
- `--no-git-init`：跳过 `git init`。
- `--local-source DIR`：强制使用本地模板目录。
- `--repo URL --ref REF`：强制从远程仓库 clone 指定版本。
- 模板来源优先级：显式 `--local-source` / `--repo` / `--ref` > 已安装 bundle > 当前 checkout > 默认远端 clone。

## 方式一：直接从仓库导出

### A. 已 clone 本仓库时，直接导出

```bash
git clone ssh://wonka@mac-hulk:222/wonka/init-my-project.git
cd init-my-project
./init-my-project /path/to/target opencode --no-git-init
```

预览导出：

```bash
./init-my-project /path/to/target opencode --dry-run --no-git-init
```

如果目标环境是 Codex：

```bash
./init-my-project /path/to/target codex --no-git-init
```

### B. 已安装系统命令时，强制从仓库拉取最新模板再导出

```bash
init-my-project /path/to/target opencode \
  --repo 'ssh://wonka@mac-hulk:222/wonka/init-my-project.git' \
  --ref main \
  --no-git-init
```

说明：
- 如果不显式传 `--repo` / `--ref`，已安装命令默认优先使用本地 bundle。
- 如果你要确保拿到仓库最新内容，使用上面的 `--repo ... --ref main`。

## 方式二：从仓库安装系统命令

### A. 从仓库 checkout 直接安装

```bash
git clone ssh://wonka@mac-hulk:222/wonka/init-my-project.git
cd init-my-project
./scripts/install-bundle.sh --prefix ~/.local
```

安装后验证：

```bash
~/.local/bin/init-my-project --help
```

安装后的执行模型：
- `~/.local/bin/init-my-project` 是一个很小的 wrapper。
- 真正的脚本和模板在 `~/.local/share/init-my-project/`。
- 所以仓库目录移动、删除后，系统命令仍可继续运行。

## 方式三：生成安装文件并在目标机上一条命令安装

### A. 在打包机生成安装文件

```bash
./scripts/package-bundle.sh
```

生成物：
- `dist/init-my-project-bundle.tar.gz`
- `dist/install-from-tarball.sh`

### B. 把这两个文件发到目标机同一目录

目标机只需执行：

```bash
./install-from-tarball.sh --prefix ~/.local
```

如果 tarball 文件名或路径不是默认值，也可以显式指定：

```bash
./install-from-tarball.sh /path/to/init-my-project-bundle.tar.gz --prefix ~/.local
```

安装后验证：

```bash
~/.local/bin/init-my-project --help
```

说明：
- `install-from-tarball.sh` 默认会寻找与自己同目录的 `init-my-project-bundle.tar.gz`。
- 如果你希望通过仓库页面分发安装文件，发布时需要把 `dist/` 里的这两个文件作为附件、制品或可下载文件一起提供。

## 常见场景

### 1. 我只想导出一个项目，不想安装系统命令

```bash
git clone ssh://wonka@mac-hulk:222/wonka/init-my-project.git
cd init-my-project
./init-my-project /path/to/project minimal --local-source . --no-git-init
```

### 2. 我想在服务器上长期保留这个命令

```bash
git clone ssh://wonka@mac-hulk:222/wonka/init-my-project.git
cd init-my-project
./scripts/install-bundle.sh --prefix ~/.local
```

### 3. 我想把安装文件发给另一台服务器

```bash
./scripts/package-bundle.sh
scp dist/init-my-project-bundle.tar.gz dist/install-from-tarball.sh user@server:/tmp/init-my-project/
```

然后在目标机：

```bash
cd /tmp/init-my-project
./install-from-tarball.sh --prefix ~/.local
```

## 仓库内常用脚本

- `./init-my-project`：导出 bootstrap 内容。
- `./scripts/install-bundle.sh`：把当前仓库复制安装到系统 prefix。
- `./scripts/package-bundle.sh`：生成 tarball 和 tarball 安装器。
- `./scripts/install-from-tarball.sh`：从 tarball 安装到系统 prefix。

## 快速验证

本地开发常用：

```bash
bash -n init-my-project
./init-my-project /tmp/init-my-project-test opencode --local-source . --dry-run --no-git-init
./scripts/package-bundle.sh
./dist/install-from-tarball.sh --prefix /tmp/init-my-project-prefix
/tmp/init-my-project-prefix/bin/init-my-project /tmp/init-my-project-out minimal --no-git-init
```
