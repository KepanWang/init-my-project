---
name: speckit-git-remote
description: 检测用于 GitHub 集成的 Git remote URL
compatibility: Requires spec-kit project structure with .specify/ directory
metadata:
  author: github-spec-kit
  source: git:commands/speckit.git.remote.md
---

# 检测 Git Remote URL

检测 Git remote URL，以便与 GitHub 服务集成（例如创建 issue）。

## 前置条件

- 运行 `git rev-parse --is-inside-work-tree 2>/dev/null` 检查 Git 是否可用
- 如果 Git 不可用，输出警告并返回空结果：
  ```
  [specify] Warning: Git repository not detected; cannot determine remote URL
  ```

## 执行

运行以下命令获取 remote URL：

```bash
git config --get remote.origin.url
```

## 输出

解析 remote URL，并确定：

1. **仓库 owner**：从 URL 中提取（例如从 `https://github.com/github/spec-kit.git` 提取 `github`）
2. **仓库名称**：从 URL 中提取（例如从 `https://github.com/github/spec-kit.git` 提取 `spec-kit`）
3. **是否为 GitHub**：该 remote 是否指向 GitHub 仓库

支持的 URL 格式：
- HTTPS：`https://github.com/<owner>/<repo>.git`
- SSH：`git@github.com:<owner>/<repo>.git`

> [!CAUTION]
> 只有在 remote URL 真实指向 `github.com` 时，才报告为 GitHub 仓库。
> 如果 URL 格式不匹配，不要假设它是 GitHub。

## 优雅降级

如果 Git 未安装、当前目录不是 Git 仓库，或未配置 remote：
- 返回空结果
- 不要报错，其他 workflow 应在没有 Git remote 信息的情况下继续运行
