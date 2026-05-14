---
name: "project-index"
description: "读取或更新 .my-project/raw/ 项目索引，帮助后来的 agent 以小上下文快速理解项目结构。"
compatibility: "Project workflow skill"
metadata:
  author: "init-my-project"
  source: ".my-project/raw/indexing.md"
---

# Project Index

当需要快速理解项目结构，或当项目结构、模块职责、关键入口发生变化时，使用此 skill。

优先读取：

- `.my-project/raw/README.md`
- `.my-project/raw/system.md`
- `.my-project/raw/frontend.md`
- `.my-project/raw/backend.md`
- `.my-project/raw/indexing.md`

更新索引时：

- 先写职责、入口、边界、依赖
- 只写稳定事实，不复制大段实现细节
- 若是重大结构改版，再把旧索引快照放进 `.my-project/raw/archive/`
