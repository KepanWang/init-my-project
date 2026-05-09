---
name: speckit-git-commit
description: 在 Spec Kit 命令完成后自动提交变更
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: git:commands/speckit.git.commit.md
---

# Auto-Commit Changes

在 Spec Kit 命令完成后，自动暂存并提交所有变更。

## 行为

该命令作为 core command 的前置或后置 hook 被调用。它会：

1. 从 hook 上下文确定事件名（例如由 `after_specify` 触发时事件名就是 `after_specify`；由 `before_plan` 触发时就是 `before_plan`）
2. 检查 `.specify/extensions/git/git-config.yml` 中的 `auto_commit` 配置段
3. 查看该事件对应的 key 是否启用了 auto-commit
4. 若没有事件级配置，则回退到 `auto_commit.default`
5. 若配置了该命令的 `message`，则使用该 message；否则使用默认 message
6. 如果已启用且存在未提交变更，则执行 `git add .` + `git commit`

## 执行

先根据触发该命令的 hook 确定事件名，再运行脚本：

- **Bash**: `.specify/extensions/git/scripts/bash/auto-commit.sh <event_name>`
- **PowerShell**: `.specify/extensions/git/scripts/powershell/auto-commit.ps1 <event_name>`

将 `<event_name>` 替换为真实 hook 事件（例如 `after_specify`、`before_plan`、`after_implement`）。

## 配置

在 `.specify/extensions/git/git-config.yml` 中：

```yaml
auto_commit:
  default: false          # 全局开关，设为 true 则对所有命令启用
  after_specify:
    enabled: true          # 命令级覆盖
    message: "[Spec Kit] Add specification"
  after_plan:
    enabled: false
    message: "[Spec Kit] Add implementation plan"
```

## 优雅降级

- 如果 Git 不可用或当前目录不是仓库：警告后跳过
- 如果配置文件不存在：跳过（默认关闭）
- 如果没有可提交变更：输出提示并跳过
