---
description: 基于现有设计产物，将现有任务转换为可执行、按依赖顺序排列的 GitHub issues。
tools: ['github/github-mcp-server/issue_write']
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行纲要

1. 在仓库根目录运行 `.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`，并解析 `FEATURE_DIR` 和 `AVAILABLE_DOCS` 列表。所有路径都必须是绝对路径。对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。
1. 从执行结果中提取 **tasks** 的路径。
1. 通过以下命令获取 Git remote：

```bash
git config --get remote.origin.url
```

> [!CAUTION]
> 只有当 remote 是 GitHub URL 时，才允许继续后续步骤

1. 对列表中的每个任务，使用 GitHub MCP server 在与 Git remote 对应的仓库中创建新的 issue。

> [!CAUTION]
> 在任何情况下，都绝不能在与 remote URL 不匹配的仓库中创建 issue
