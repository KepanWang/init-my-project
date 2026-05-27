---
description: 基于现有设计产物，为该功能生成一个可执行、按依赖顺序排列的 tasks.md。
handoffs: 
  - label: 分析一致性
    agent: speckit.analyze
    prompt: 执行项目一致性分析
    send: true
  - label: 实现项目
    agent: speckit.implement
    prompt: 分阶段开始实现
    send: true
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
    
     在继续执行下方 Outline 之前，先等待该 hook 命令的结果。
    ```
- 如果没有注册任何 hook，或 `.specify/extensions.yml` 不存在，则静默跳过

## 执行纲要

1. **准备**：在仓库根目录运行 `.specify/scripts/bash/setup-tasks.sh --json`，并解析 `FEATURE_DIR`、`TASKS_TEMPLATE` 和 `AVAILABLE_DOCS` 列表。若返回了 `FEATURE_DIR` 或 `TASKS_TEMPLATE`，它们都必须是绝对路径。`AVAILABLE_DOCS` 表示 `FEATURE_DIR` 下可用的文档名或相对路径，例如 `research.md` 或 `contracts/`。对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。

2. **加载设计文档**：从 `FEATURE_DIR` 读取：
   - **必需**：`plan.md`（tech stack、libraries、structure），`spec.md`（带优先级的 user stories）
   - **可选**：`data-model.md`（entities）、`contracts/`（interface contracts）、`research.md`（决策记录）、`quickstart.md`（测试场景）
   - 说明：并非所有项目都有这些文档。应基于实际可用文档生成 tasks。

3. **执行任务生成流程**：
    - 读取 `plan.md`，提取 tech stack、libraries 和项目结构
    - 读取 `spec.md`，提取 user stories 及其优先级（P1、P2、P3 等）
    - 如果存在 `data-model.md`：提取 entities，并映射到 user stories
    - 如果存在 `contracts/`：把 interface contracts 映射到 user stories
    - 如果存在 `research.md`：提取 setup 阶段需要的决策信息
    - 按 user story 组织并生成 tasks（见下方 Task Generation Rules）
    - 生成展示 user story 完成顺序的依赖图
    - 为每个 user story 生成并行执行示例
    - 校验 task 完整性（确保每个 user story 都具备所需任务，并且可独立测试）

4. **生成 tasks.md**：优先读取 `TASKS_TEMPLATE` 指向的模板作为结构来源；如果 `TASKS_TEMPLATE` 为空，则回退到 `.specify/templates/tasks-template.md`。并填入：
    - 从 `plan.md` 中获取正确的 feature 名称
    - Phase 1：Setup tasks（项目初始化）
    - Phase 2：Foundational tasks（所有 user stories 的阻塞性前置条件）
    - Phase 3+：每个 user story 一个 phase（按 `spec.md` 中的优先级顺序）
    - 每个 phase 都包含：story 目标、独立验证标准、测试任务（如有要求）、实现任务
    - Final Phase：Polish 与 cross-cutting concerns
    - 所有 tasks 都必须遵循严格的 checklist 格式（见下方 Task Generation Rules）
    - 每个 task 都要写清楚文件路径
    - 依赖章节需展示 story 完成顺序
    - 为每个 story 提供并行执行示例
    - 包含实现策略章节（MVP first、incremental delivery）

5. **汇报结果**：输出生成后的 `tasks.md` 路径以及摘要：
    - 总任务数
    - 每个 user story 的任务数
    - 识别出的并行机会
    - 每个 story 的独立验证标准
    - 建议的 MVP 范围（通常是 User Story 1）
    - 格式校验：确认所有 tasks 都符合 checklist 格式（checkbox、ID、labels、file paths）

6. **检查 extension hooks**：`tasks.md` 生成后，检查项目根目录下是否存在 `.specify/extensions.yml`。
- 先运行 `python3 .my-project/scripts/harness.py run-hook after_tasks`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。
- 如果存在，读取它并查找 `hooks.after_tasks` 下的条目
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

任务生成上下文：$ARGUMENTS

生成的 `tasks.md` 应当可以直接执行。每个任务都必须足够具体，使得 LLM 在不依赖额外上下文的情况下也能完成。

## 任务生成规则

**关键要求**：任务**必须**按 user story 组织，以支持独立实现与独立测试。

**Tests 是可选项**：只有当 feature specification 明确要求，或用户明确要求采用 TDD 时，才生成测试任务。

### Checklist 格式（必需）

每个任务都**必须严格遵循**以下格式：

```text
- [ ] [TaskID] [P?] [Story?] Description with file path
```

**格式组成部分**：

1. **Checkbox**：始终以 `- [ ]` 开头（markdown checkbox）
2. **Task ID**：按执行顺序递增编号（T001、T002、T003...）
3. **[P] 标记**：仅当任务可并行执行时才加上（不同文件，且不依赖未完成任务）
4. **[Story] 标签**：仅 user story 阶段的任务必须包含
   - Format: [US1], [US2], [US3], etc. (maps to user stories from spec.md)
   - Setup phase: NO story label
   - Foundational phase: NO story label  
   - User Story phases: MUST have story label
   - Polish phase: NO story label
5. **Description**：清晰动作描述，并包含准确文件路径

**示例**：

- ✅ CORRECT: `- [ ] T001 Create project structure per implementation plan`
- ✅ CORRECT: `- [ ] T005 [P] Implement authentication middleware in src/middleware/auth.py`
- ✅ CORRECT: `- [ ] T012 [P] [US1] Create User model in src/models/user.py`
- ✅ CORRECT: `- [ ] T014 [US1] Implement UserService in src/services/user_service.py`
- ❌ WRONG: `- [ ] Create User model`（缺少 ID 和 Story label）
- ❌ WRONG: `T001 [US1] Create model`（缺少 checkbox）
- ❌ WRONG: `- [ ] [US1] Create User model`（缺少 Task ID）
- ❌ WRONG: `- [ ] T001 [US1] Create model`（缺少文件路径）

### 任务组织方式

1. **基于 User Stories（spec.md）** - 主组织方式：
   - 每个 user story（P1、P2、P3...）都应有自己的 phase
   - 将所有相关组件映射到对应 story：
      - 该 story 需要的 Models
      - 该 story 需要的 Services
      - 该 story 需要的 Interfaces/UI
      - 如果要求测试：该 story 专属的 Tests
   - 标记 story 之间的依赖关系（大多数 stories 应保持独立）

2. **基于 Contracts**：
    - 将每个 interface contract 映射到它服务的 user story
    - 如果要求测试：为每个 interface contract 在对应 story 的实现前加入一个 contract test task [P]

3. **基于 Data Model**：
    - 将每个 entity 映射到需要它的 user story
    - 如果某个 entity 服务多个 stories：放到最早的 story 或 Setup phase
    - Relationships 应映射到对应 story phase 中的 service layer tasks

4. **基于 Setup/Infrastructure**：
    - Shared infrastructure → Setup phase（Phase 1）
    - Foundational/blocking tasks → Foundational phase（Phase 2）
    - Story-specific setup → 放入对应 story 的 phase 中

### 阶段结构

- **Phase 1**：Setup（项目初始化）
- **Phase 2**：Foundational（阻塞性前置条件，**必须**在 user stories 之前完成）
- **Phase 3+**：按优先级排列的 User Stories（P1、P2、P3...）
  - 每个 story 内部顺序：Tests（如有要求）→ Models → Services → Endpoints → Integration
  - 每个阶段都应形成一个完整且可独立测试的增量
- **Final Phase**：Polish 与 Cross-Cutting Concerns
