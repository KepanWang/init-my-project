---
name: speckit-git-validate
description: 校验当前分支是否符合 feature 分支命名规范
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: git:commands/speckit.git.validate.md
---

# 校验 Feature 分支

校验当前 Git 分支是否符合预期的 feature 分支命名规范。

## 前置条件

- 运行 `git rev-parse --is-inside-work-tree 2>/dev/null` 检查 Git 是否可用
- 如果 Git 不可用，输出警告并跳过校验：
  ```
  [specify] Warning: Git repository not detected; skipped branch validation
  ```

## 校验规则

获取当前分支名：

```bash
git rev-parse --abbrev-ref HEAD
```

分支名必须匹配以下模式之一：

1. **Sequential**：`^[0-9]{3,}-`（例如 `001-feature-name`、`042-fix-bug`、`1000-big-feature`）
2. **Timestamp**：`^[0-9]{8}-[0-9]{6}-`（例如 `20260319-143022-feature-name`）

## 执行

如果当前位于 feature 分支（匹配任一模式）：
- 输出：`✓ On feature branch: <branch-name>`
- 检查 `specs/` 下是否存在对应的 spec 目录：
  - 对 sequential 分支，查找 `specs/<prefix>-*`，其中 prefix 与数字部分一致
  - 对 timestamp 分支，查找 `specs/<prefix>-*`，其中 prefix 与 `YYYYMMDD-HHMMSS` 部分一致
- 若存在 spec 目录：`✓ Spec directory found: <path>`
- 若缺少 spec 目录：`⚠ No spec directory found for prefix <prefix>`

如果当前**不在** feature 分支上：
- 输出：`✗ Not on a feature branch. Current branch: <branch-name>`
- 输出：`Feature branches should be named like: 001-feature-name or 20260319-143022-feature-name`

## 优雅降级

如果 Git 未安装或当前目录不是 Git 仓库：
- 回退检查 `SPECIFY_FEATURE` 环境变量
- 若已设置，则按上述命名模式校验该值
- 若未设置，则输出警告并跳过校验
