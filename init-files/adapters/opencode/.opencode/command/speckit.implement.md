---
description: 通过处理并执行 tasks.md 中定义的全部任务来落实实现计划。
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行前检查

先运行 `python3 .my-project/scripts/harness.py run-hook before_implement`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。

只有 `/speckit.analyze` 已同步为 passed 且没有 pending analyze conflicts 时，才允许进入 implementation。

**检查 extension hooks（在 implementation 之前）**：
- 检查项目根目录下是否存在 `.specify/extensions.yml`
- 如果存在，读取它并查找 `hooks.before_implement` 下的条目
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

1. 在仓库根目录运行 `.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`，并解析 `FEATURE_DIR` 和 `AVAILABLE_DOCS` 列表。所有路径都必须是绝对路径。对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。

2. **检查 checklists 状态**（如果存在 `FEATURE_DIR/checklists/`）：
   - 只扫描 active checklist：`checklists/current.md`，以及 `checklists/` 根目录下未标记 `Superseded: true` 的 `.md` 文件
   - 跳过 `checklists/archive/` 和已 superseded 的 checklist；它们只作为历史记录，不参与 implementation gate
   - For each active checklist, count:
     - Total items: All lines matching `- [ ]` or `- [X]` or `- [x]`
     - Completed items: Lines matching `- [X]` or `- [x]`
     - Incomplete items: Lines matching `- [ ]`
   - Create a status table:

     ```text
     | Checklist | Total | Completed | Incomplete | Status |
     |-----------|-------|-----------|------------|--------|
     | ux.md     | 12    | 12        | 0          | ✓ PASS |
     | test.md   | 8     | 5         | 3          | ✗ FAIL |
     | security.md | 6   | 6         | 0          | ✓ PASS |
     ```

     - 计算整体状态：
      - **PASS**：所有 checklists 的 incomplete item 数都为 0
      - **FAIL**：存在一个或多个 checklist 仍有 incomplete items

     - **如果存在未完成的 checklist**：
      - 展示包含 incomplete item 数量的表格
      - **停止**并询问：`Some checklists are incomplete. Do you want to proceed with implementation anyway? (yes/no)`
      - 在继续前等待用户回复
      - 如果用户回复 `no`、`wait` 或 `stop`，则终止执行
      - 如果用户回复 `yes`、`proceed` 或 `continue`，则继续执行第 3 步

     - **如果所有 checklists 都已完成**：
      - 展示所有 checklist 均通过的表格
      - 自动继续执行第 3 步

3. 加载并分析 implementation 上下文：
   - **必需**：读取 `tasks.md`，获取完整任务列表和执行计划
   - **必需**：读取 `plan.md`，获取 tech stack、architecture 和文件结构
   - **如果存在**：读取 `data-model.md`，获取 entities 和 relationships
   - **如果存在**：读取 `contracts/`，获取 API 规格与测试要求
   - **如果存在**：读取 `research.md`，获取技术决策与约束
   - **如果存在**：读取 `.specify/memory/constitution.md`，获取 governance constraints
   - **如果存在**：读取 `quickstart.md`，获取集成场景

4. **项目准备校验**：
    - **必需**：根据项目实际情况创建/校验 ignore 文件：

    **检测与创建逻辑**：
    - 通过以下命令是否成功执行，判断该仓库是否为 git repo（如果是，则创建/校验 `.gitignore`）：

     ```sh
     git rev-parse --git-dir 2>/dev/null
     ```

    - 检查是否存在 `Dockerfile*`，或 `plan.md` 中是否涉及 Docker → 创建/校验 `.dockerignore`
    - 检查是否存在 `.eslintrc*` → 创建/校验 `.eslintignore`
    - 检查是否存在 `eslint.config.*` → 确保配置中的 `ignores` 条目覆盖所需模式
    - 检查是否存在 `.prettierrc*` → 创建/校验 `.prettierignore`
    - 检查是否存在 `.npmrc` 或 `package.json` → 创建/校验 `.npmignore`（如果需要发布）
    - 检查是否存在 terraform 文件（`*.tf`）→ 创建/校验 `.terraformignore`
    - 检查是否需要 `.helmignore`（存在 helm charts）→ 创建/校验 `.helmignore`

    **如果 ignore 文件已存在**：校验其是否包含关键模式，只追加缺失的关键项
    **如果 ignore 文件不存在**：根据检测到的技术栈创建完整模式集

    **按技术分类的常见模式**（来自 `plan.md` 的 tech stack）：
   - **Node.js/JavaScript/TypeScript**: `node_modules/`, `dist/`, `build/`, `*.log`, `.env*`
   - **Python**: `__pycache__/`, `*.pyc`, `.venv/`, `venv/`, `dist/`, `*.egg-info/`
   - **Java**: `target/`, `*.class`, `*.jar`, `.gradle/`, `build/`
   - **C#/.NET**: `bin/`, `obj/`, `*.user`, `*.suo`, `packages/`
   - **Go**: `*.exe`, `*.test`, `vendor/`, `*.out`
   - **Ruby**: `.bundle/`, `log/`, `tmp/`, `*.gem`, `vendor/bundle/`
   - **PHP**: `vendor/`, `*.log`, `*.cache`, `*.env`
   - **Rust**: `target/`, `debug/`, `release/`, `*.rs.bk`, `*.rlib`, `*.prof*`, `.idea/`, `*.log`, `.env*`
   - **Kotlin**: `build/`, `out/`, `.gradle/`, `.idea/`, `*.class`, `*.jar`, `*.iml`, `*.log`, `.env*`
   - **C++**: `build/`, `bin/`, `obj/`, `out/`, `*.o`, `*.so`, `*.a`, `*.exe`, `*.dll`, `.idea/`, `*.log`, `.env*`
   - **C**: `build/`, `bin/`, `obj/`, `out/`, `*.o`, `*.a`, `*.so`, `*.exe`, `*.dll`, `autom4te.cache/`, `config.status`, `config.log`, `.idea/`, `*.log`, `.env*`
   - **Swift**: `.build/`, `DerivedData/`, `*.swiftpm/`, `Packages/`
   - **R**: `.Rproj.user/`, `.Rhistory`, `.RData`, `.Ruserdata`, `*.Rproj`, `packrat/`, `renv/`
   - **Universal**: `.DS_Store`, `Thumbs.db`, `*.tmp`, `*.swp`, `.vscode/`, `.idea/`

    **工具相关模式**：
   - **Docker**: `node_modules/`, `.git/`, `Dockerfile*`, `.dockerignore`, `*.log*`, `.env*`, `coverage/`
   - **ESLint**: `node_modules/`, `dist/`, `build/`, `coverage/`, `*.min.js`
   - **Prettier**: `node_modules/`, `dist/`, `build/`, `coverage/`, `package-lock.json`, `yarn.lock`, `pnpm-lock.yaml`
   - **Terraform**: `.terraform/`, `*.tfstate*`, `*.tfvars`, `.terraform.lock.hcl`
   - **Kubernetes/k8s**: `*.secret.yaml`, `secrets/`, `.kube/`, `kubeconfig*`, `*.key`, `*.crt`

5. 解析 `tasks.md` 结构并提取：
   - **任务阶段**：Setup、Tests、Core、Integration、Polish
   - **任务依赖**：串行与并行执行规则
   - **任务细节**：ID、description、file paths、并行标记 [P]
   - **执行流程**：执行顺序与依赖要求

6. 按任务计划执行 implementation：
   - **按阶段执行**：完成当前阶段后再进入下一阶段
   - **遵守依赖关系**：串行任务按顺序执行，并行任务 [P] 可同时进行  
   - **遵循 TDD 方式**：先执行测试任务，再执行对应的实现任务
   - **按文件协调**：影响同一文件的任务必须串行执行
   - **设置校验检查点**：每个阶段完成后都先验证，再继续后续阶段

7. implementation 执行规则：
   - **先做 Setup**：初始化项目结构、依赖和配置
   - **测试先于代码**：如果需要为 contracts、entities 和 integration scenarios 编写测试，则先写测试
   - **核心开发**：实现 models、services、CLI commands、endpoints
   - **集成工作**：处理 database connections、middleware、logging、external services
   - **收尾与校验**：unit tests、performance optimization、documentation

8. 进度跟踪与错误处理：
   - 每完成一个任务后汇报进度
   - 如果任何非并行任务失败，立即停止执行
   - 对于并行任务 [P]，继续完成成功的任务，并报告失败项
   - 提供带上下文的清晰错误信息，便于调试
   - 如果 implementation 无法继续，给出下一步建议
   - **重要**：对已经完成的任务，务必在 `tasks.md` 中将对应项标记为 `[X]`

9. 完成校验：
   - 确认所有必需任务都已完成
   - 检查已实现功能是否与原始规格一致
   - 验证测试已通过且覆盖率满足要求
   - 确认 implementation 遵循 technical plan
   - 输出最终状态以及已完成工作的摘要

注意：该命令假定 `tasks.md` 中已经存在完整的任务拆解。如果任务不完整或缺失，应建议先运行 `/speckit.tasks` 重新生成任务列表。

10. **检查 extension hooks**：完成校验后，先运行 `python3 .my-project/scripts/harness.py run-hook after_implement`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。再检查项目根目录下是否存在 `.specify/extensions.yml`。
     - 如果存在，读取它并查找 `hooks.after_implement` 下的条目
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
