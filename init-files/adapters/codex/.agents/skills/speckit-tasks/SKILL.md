---
name: "speckit-tasks"
description: "基于现有设计产物，为该功能生成一个可执行、按依赖顺序排列的 tasks.md。"
compatibility: "Requires spec-kit project structure with .specify/ directory"
metadata:
  author: "github-spec-kit"
  source: "templates/commands/tasks.md"
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行前检查

先运行 `python3 .my-project/scripts/harness.py run-hook before_tasks`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。

**检查 extension hooks（在生成 tasks 之前）**：
- 检查项目根目录下是否存在 `.specify/extensions.yml`
- 如果存在，读取它并查找 `hooks.before_tasks` 下的条目
- 如果 YAML 无法解析或内容无效，静默跳过 hook 检查并正常继续
- 过滤掉 `enabled` 被显式设置为 `false` 的 hook。没有 `enabled` 字段的 hook 默认视为启用。
- 对每个剩余的 hook，**不要**尝试解析或求值其 `condition` 表达式
- 对每个可执行 hook，根据其 `optional` 标志输出对应内容；若不存在则静默跳过

## 执行纲要

1. **准备**：在仓库根目录运行 `.specify/scripts/bash/setup-tasks.sh --json`，并解析 `FEATURE_DIR`、`TASKS_TEMPLATE` 和 `AVAILABLE_DOCS`。若返回了 `FEATURE_DIR` 或 `TASKS_TEMPLATE`，它们都必须是绝对路径。`AVAILABLE_DOCS` 表示 `FEATURE_DIR` 下可用的文档名或相对路径，例如 `research.md` 或 `contracts/`。对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。
2. **加载设计文档**：从 `FEATURE_DIR` 读取：
   - **必需**：`plan.md`（tech stack、libraries、structure）、`spec.md`（带优先级的 user stories）
   - **可选**：`data-model.md`、`contracts/`、`research.md`、`quickstart.md`
   - 并非所有项目都有这些文档，应基于实际可用内容生成 tasks
3. **执行任务生成流程**：
   - 读取 `plan.md` 并提取 tech stack、libraries、项目结构
   - 读取 `spec.md` 并提取 user stories 及其优先级（P1、P2、P3...）
   - 如果存在 `data-model.md`：提取 entities 并映射到 user stories
   - 如果存在 `contracts/`：将 interface contracts 映射到 user stories
   - 如果存在 `research.md`：提取用于 setup tasks 的决策
   - 按 user story 组织生成 tasks
   - 生成依赖图，展示 user story 完成顺序
   - 为每个 story 生成并行执行示例
   - 校验任务完整性（每个 story 都具备独立可测试所需的任务）
4. **生成 tasks.md**：优先使用 `TASKS_TEMPLATE` 指向的模板作为结构来源；如果 `TASKS_TEMPLATE` 为空，则回退到 `.specify/templates/tasks-template.md`。填入：
   - 正确的功能名
   - Phase 1：Setup tasks
   - Phase 2：Foundational tasks
   - Phase 3+：每个 user story 一个阶段，按优先级排序
   - 每个阶段包含：story goal、independent test criteria、tests（如有要求）、implementation tasks
   - Final Phase：Polish 与 cross-cutting concerns
   - 每个任务都必须使用严格 checklist 格式、带清晰文件路径、依赖说明和并行示例
   - 包含 MVP first / incremental delivery 的 implementation strategy
5. **汇报结果**：输出生成后的 `tasks.md` 路径及摘要：
   - 总任务数
   - 每个 user story 的任务数
   - 识别出的并行机会
   - 每个 story 的独立测试标准
   - 建议的 MVP 范围（通常是 User Story 1）
   - 格式校验结果：确认所有 tasks 都符合 checklist 格式
6. **检查 extension hooks**：`tasks.md` 生成后，先运行 `python3 .my-project/scripts/harness.py run-hook after_tasks`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。再按与前置 hook 相同的规则检查其他非 Harness hook。

完成 tasks sync 后，下一步必须是 `$speckit-analyze`。不得并行或直接启动 `$speckit-implement`。

任务生成上下文：$ARGUMENTS

生成的 `tasks.md` 应当可以直接执行。每个任务都必须足够具体，使 LLM 在不依赖额外上下文的情况下也能完成。

## 任务生成规则

**关键要求**：任务**必须**按 user story 组织，以支持独立实现与独立测试。

**Tests 是可选项**：只有当 feature specification 明确要求，或用户明确要求采用 TDD 时，才生成测试任务。

### Checklist 格式（必需）

每个任务都**必须严格遵循**以下格式：

```text
- [ ] [TaskID] [P?] [Story?] Description with file path
```

1. **Checkbox**：始终以 `- [ ]` 开头
2. **Task ID**：按执行顺序递增编号（T001、T002、T003...）
3. **[P] 标记**：仅当任务可并行执行时才加上
4. **[Story] 标签**：仅 user story 阶段任务必须包含，格式如 `[US1]`
5. **Description**：清晰动作描述，并包含准确文件路径

### 任务组织方式

1. **基于 User Stories（spec.md）**：每个 story 自成一个 phase，并将 models、services、interfaces/UI、tests 映射到对应故事。
2. **基于 Contracts**：每个 interface contract 映射到其服务的 user story；如要求测试，则在实现前加入 contract test task。
3. **基于 Data Model**：将 entities 映射到需要它们的 story；若被多个故事共享，则放在最早阶段或 Setup 阶段。
4. **基于 Setup/Infrastructure**：共享基础设施放在 Setup，阻塞任务放在 Foundational，story 专属准备放到对应阶段。

### 阶段结构

- **Phase 1**：Setup（项目初始化）
- **Phase 2**：Foundational（阻塞性前置条件，**必须**先于所有 user stories 完成）
- **Phase 3+**：按优先级排列的 User Stories（P1、P2、P3...）
- **Final Phase**：Polish 与 Cross-Cutting Concerns
