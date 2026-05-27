---
name: "speckit-taskstoissues"
description: "基于现有设计产物，将现有任务转换为可执行、按依赖顺序排列的 GitHub issues。"
compatibility: "Requires spec-kit project structure with .specify/ directory"
metadata:
  author: "github-spec-kit"
  source: "templates/commands/taskstoissues.md"
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行前检查

**检查 extension hooks（在 tasks 转 issue 之前）**：
- 检查项目根目录下是否存在 `.specify/extensions.yml`
- 如果存在，读取它并查找 `hooks.before_taskstoissues` 下的条目
- 如果 YAML 无法解析或内容无效，静默跳过 hook 检查并正常继续
- 过滤掉 `enabled` 被显式设置为 `false` 的 hook。没有 `enabled` 字段的 hook 默认视为启用。
- 对每个剩余的 hook，**不要**尝试解析或求值其 `condition` 表达式：
  - 如果 hook 没有 `condition` 字段，或其值为 null/空，则视为可执行
  - 如果 hook 定义了非空的 `condition`，跳过该 hook，并将条件求值留给 HookExecutor 实现
- 对每个可执行 hook，根据其 `optional` 标志输出以下内容：
  - **可选 hook**（`optional: true`）：
    ```
    ## Extension Hooks

    **Optional Pre-Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```
  - **强制 hook**（`optional: false`）：
    ```
    ## Extension Hooks

    **Automatic Pre-Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}  # non-Harness hooks only; Harness hooks must run directly

    Wait for the result of the hook command before proceeding to the Outline.
    ```
- 如果没有注册任何 hook，或 `.specify/extensions.yml` 不存在，则静默跳过

## 执行纲要

1. 在仓库根目录运行 `.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`，并解析 `FEATURE_DIR` 和 `AVAILABLE_DOCS` 列表。所有路径都必须是绝对路径。对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。
2. 从执行结果中提取 **tasks** 的路径。
3. 通过以下命令获取 Git remote：

```bash
git config --get remote.origin.url
```

> [!CAUTION]
> 只有当 remote 是 GitHub URL 时，才允许继续后续步骤。

4. 对列表中的每个任务，使用 GitHub MCP server 在与 Git remote 对应的仓库中创建新的 issue。

> [!CAUTION]
> 在任何情况下，都绝不能在与 remote URL 不匹配的仓库中创建 issue。

## 执行后检查

**检查 extension hooks（在 tasks 转 issue 之后）**：
检查项目根目录下是否存在 `.specify/extensions.yml`。
- 如果存在，读取它并查找 `hooks.after_taskstoissues` 下的条目
- 如果 YAML 无法解析或内容无效，静默跳过 hook 检查并正常继续
- 过滤掉 `enabled` 被显式设置为 `false` 的 hook。没有 `enabled` 字段的 hook 默认视为启用。
- 对每个剩余的 hook，**不要**尝试解析或求值其 `condition` 表达式：
  - 如果 hook 没有 `condition` 字段，或其值为 null/空，则视为可执行
  - 如果 hook 定义了非空的 `condition`，跳过该 hook，并将条件求值留给 HookExecutor 实现
- 对每个可执行 hook，根据其 `optional` 标志输出以下内容：
  - **可选 hook**（`optional: true`）：
    ```
    ## Extension Hooks

    **Optional Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```
  - **强制 hook**（`optional: false`）：
    ```
    ## Extension Hooks

    **Automatic Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}  # non-Harness hooks only; Harness hooks must run directly
    ```
- 如果没有注册任何 hook，或 `.specify/extensions.yml` 不存在，则静默跳过
