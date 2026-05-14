# Git 分支 Workflow 扩展

为 Spec Kit 提供 Git 仓库初始化、feature 分支创建、编号（顺序号/时间戳）、校验、remote 检测和自动提交。

## 概览

该扩展以可选、自包含模块的形式提供 Git 操作，负责：

- **Repository initialization**：支持可配置 commit message 的仓库初始化
- **Feature branch creation**：支持顺序号（`001-feature-name`）或时间戳（`20260319-143022-feature-name`）的 feature 分支创建
- **Branch validation**：确保分支符合命名规范
- **Git remote detection**：为 GitHub 集成检测 Git remote（如创建 issue）
- **Auto-commit**：在核心命令后自动提交（可按命令单独配置，并自定义消息）

## 命令

| Command | 说明 |
|---------|------|
| `speckit.git.initialize` | 使用可配置 commit message 初始化 Git 仓库 |
| `speckit.git.feature` | 创建带顺序号或时间戳编号的 feature 分支 |
| `speckit.git.validate` | 校验当前分支是否符合 feature 分支命名规范 |
| `speckit.git.remote` | 为 GitHub 集成检测 Git remote URL |
| `speckit.git.commit` | 自动提交变更（可按命令启用/禁用并配置消息） |

## Hooks

| Event | Command | Optional | 说明 |
|-------|---------|----------|------|
| `before_constitution` | `speckit.git.initialize` | No | 在 constitution 之前初始化 git 仓库 |
| `before_specify` | `speckit.git.feature` | No | 在 specification 前创建 feature 分支 |
| `before_clarify` | `speckit.git.commit` | Yes | 在 clarification 前提交未提交变更 |
| `before_plan` | `speckit.git.commit` | Yes | 在 planning 前提交未提交变更 |
| `before_tasks` | `speckit.git.commit` | Yes | 在 task 生成前提交未提交变更 |
| `before_implement` | `speckit.git.commit` | Yes | 在 implementation 前提交未提交变更 |
| `before_checklist` | `speckit.git.commit` | Yes | 在 checklist 前提交未提交变更 |
| `before_analyze` | `speckit.git.commit` | Yes | 在 analysis 前提交未提交变更 |
| `before_taskstoissues` | `speckit.git.commit` | Yes | 在 issue 同步前提交未提交变更 |
| `after_constitution` | `speckit.git.commit` | Yes | constitution 更新后自动提交 |
| `after_specify` | `speckit.git.commit` | Yes | specification 后自动提交 |
| `after_clarify` | `speckit.git.commit` | Yes | clarification 后自动提交 |
| `after_plan` | `speckit.git.commit` | Yes | planning 后自动提交 |
| `after_tasks` | `speckit.git.commit` | Yes | task 生成后自动提交 |
| `after_implement` | `speckit.git.commit` | Yes | implementation 后自动提交 |
| `after_checklist` | `speckit.git.commit` | Yes | checklist 后自动提交 |
| `after_analyze` | `speckit.git.commit` | Yes | analysis 后自动提交 |
| `after_taskstoissues` | `speckit.git.commit` | Yes | issue 同步后自动提交 |

## 配置

配置保存在 `.specify/extensions/git/git-config.yml`：

```yaml
# 分支编号策略：`sequential` 或 `timestamp`
branch_numbering: sequential

# git init 的自定义 commit message
init_commit_message: "[Spec Kit] Initial commit"

# 按命令配置 auto-commit（默认全部关闭）
# 示例：在 specify 后启用 auto-commit
auto_commit:
  default: false
  after_specify:
    enabled: true
    message: "[Spec Kit] Add specification"
```

## 安装

```bash
# 安装内置 git 扩展（无需网络）
specify extension add git
```

## 禁用

```bash
# 禁用 git 扩展（spec 仍会创建，但不再分支）
specify extension disable git

# 重新启用
specify extension enable git
```

## 优雅降级

当未安装 Git，或当前目录不是 Git 仓库时：
- 仍会在 `specs/` 下创建 spec 目录
- 分支创建会跳过，并给出 warning
- 分支校验会跳过，并给出 warning
- remote 检测返回空结果

## 脚本

该扩展内置跨平台脚本：

- `scripts/bash/create-new-feature.sh`：Bash 实现
- `scripts/bash/git-common.sh`：共享 Git 工具（Bash）
- `scripts/powershell/create-new-feature.ps1`：PowerShell 实现
- `scripts/powershell/git-common.ps1`：共享 Git 工具（PowerShell）
