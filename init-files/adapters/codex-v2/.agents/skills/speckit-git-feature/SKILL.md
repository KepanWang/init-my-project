---
name: speckit-git-feature
description: 按顺序号或时间戳规则创建 feature 分支
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: git:commands/speckit.git.feature.md
---

# 创建 Feature 分支

为给定规格创建并切换到新的 git feature 分支。该命令**只负责分支创建**，spec 目录和文件由核心 `/speckit-specify` workflow 创建。

## User Input

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 环境变量覆盖

如果用户显式提供了 `GIT_BRANCH_NAME`（例如通过环境变量、参数或请求文本），则在调用脚本前设置 `GIT_BRANCH_NAME` 并透传给脚本。设置后：
- 脚本直接使用该值作为分支名，跳过所有前缀/后缀生成
- 忽略 `--short-name`、`--number` 和 `--timestamp`
- 若分支名以数字前缀开头，则从中提取 `FEATURE_NUM`；否则将完整分支名作为 `FEATURE_NUM`

## 前置条件

- 运行 `git rev-parse --is-inside-work-tree 2>/dev/null` 检查 Git 是否可用
- 如果 Git 不可用，警告用户并跳过分支创建

## 分支编号模式

按以下顺序检查配置，确定分支编号策略：

1. 检查 `.specify/extensions/git/git-config.yml` 中的 `branch_numbering`
2. 检查 `.specify/init-options.json` 中的 `branch_numbering`（兼容旧配置）
3. 如果都不存在，则默认使用 `sequential`

## 执行

为分支生成一个简洁短名（2-4 个词）：
- 分析功能描述并提取最关键的关键词
- 尽量使用“动作-名词”格式（例如 `add-user-auth`、`fix-payment-bug`）
- 保留技术术语和缩写（OAuth2、API、JWT 等）

根据你的平台运行对应脚本：

- **Bash**: `.specify/extensions/git/scripts/bash/create-new-feature.sh --json --short-name "<short-name>" "<feature description>"`
- **Bash (timestamp)**: `.specify/extensions/git/scripts/bash/create-new-feature.sh --json --timestamp --short-name "<short-name>" "<feature description>"`
- **PowerShell**: `.specify/extensions/git/scripts/powershell/create-new-feature.ps1 -Json -ShortName "<short-name>" "<feature description>"`
- **PowerShell (timestamp)**: `.specify/extensions/git/scripts/powershell/create-new-feature.ps1 -Json -Timestamp -ShortName "<short-name>" "<feature description>"`

**IMPORTANT**：
- 不要传 `--number`，脚本会自动决定正确的下一个编号
- 始终包含 JSON 参数（Bash 用 `--json`，PowerShell 用 `-Json`），以便可靠解析输出
- 每个 feature 只能运行一次该脚本
- JSON 输出会包含 `BRANCH_NAME` 和 `FEATURE_NUM`

## 优雅降级

如果 Git 未安装或当前目录不是 Git 仓库：
- 跳过分支创建，并输出警告：`[specify] Warning: Git repository not detected; skipped branch creation`
- 脚本仍会输出 `BRANCH_NAME` 和 `FEATURE_NUM`，供调用方引用

## 输出

脚本会输出 JSON，包含：
- `BRANCH_NAME`：分支名（例如 `003-user-auth` 或 `20260319-143022-user-auth`）
- `FEATURE_NUM`：使用的数字或时间戳前缀
