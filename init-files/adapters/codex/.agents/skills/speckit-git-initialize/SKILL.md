---
name: speckit-git-initialize
description: 初始化 Git 仓库并创建初始提交
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: git:commands/speckit.git.initialize.md
---

# 初始化 Git 仓库

如果当前项目目录还没有 Git 仓库，则初始化一个新的 Git 仓库。

## 执行

在项目根目录运行对应脚本：

- **Bash**: `.specify/extensions/git/scripts/bash/initialize-repo.sh`
- **PowerShell**: `.specify/extensions/git/scripts/powershell/initialize-repo.ps1`

如果扩展脚本不存在，则降级为：
- **Bash**: `git init && git add . && git commit -m "Initial commit from Specify template"`
- **PowerShell**: `git init; git add .; git commit -m "Initial commit from Specify template"`

脚本会在内部处理所有检查：
- 如果 Git 不可用则跳过
- 如果已经位于 Git 仓库内则跳过
- 执行 `git init`、`git add .` 和 `git commit`，并使用初始提交信息

## 可定制项

可以替换该脚本以加入项目专属的 Git 初始化步骤：
- 自定义 `.gitignore` 模板
- 默认分支命名（`git config init.defaultBranch`）
- Git LFS 配置
- Git hooks 安装
- 提交签名配置
- Git Flow 初始化

## 输出

成功时：
- `✓ Git repository initialized`

## 优雅降级

如果 Git 未安装：
- 警告用户
- 跳过仓库初始化
- 项目仍可在无 Git 情况下继续使用（仍可在 `specs/` 下创建规格）

如果 Git 已安装，但 `git init`、`git add .` 或 `git commit` 失败：
- 将错误暴露给用户
- 终止该命令，不继续使用一个只初始化了一半的仓库
