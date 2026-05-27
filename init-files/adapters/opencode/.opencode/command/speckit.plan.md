---
description: 使用 plan 模板执行实现规划流程并生成设计产物。
handoffs: 
  - label: 创建任务
    agent: speckit.tasks
    prompt: 将计划拆解为任务
    send: true
  - label: 创建检查清单
    agent: speckit.checklist
    prompt: 为以下领域创建 checklist...
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行前检查

先运行 `python3 .my-project/scripts/harness.py run-hook before_plan`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。

**检查 extension hooks（在 planning 之前）**：
- 检查项目根目录下是否存在 `.specify/extensions.yml`
- 如果存在，读取它并查找 `hooks.before_plan` 下的条目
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

1. **准备**：在仓库根目录运行 `.specify/scripts/bash/setup-plan.sh --json`，并从 JSON 中解析 `FEATURE_SPEC`、`IMPL_PLAN`、`SPECS_DIR`、`BRANCH`。对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。

2. **加载上下文**：读取 `FEATURE_SPEC` 和 `.specify/memory/constitution.md`。加载 `IMPL_PLAN` 模板（已复制完成）。

3. **执行 plan 工作流**：按照 `IMPL_PLAN` 模板中的结构执行：
   - 填写 Technical Context（未知项标记为 `NEEDS CLARIFICATION`）
   - 基于 constitution 填写 Constitution Check 章节
   - 执行 gate 评估（若存在无正当理由的违规则报 `ERROR`）
   - Phase 0：生成 `research.md`（解决全部 `NEEDS CLARIFICATION`）
   - Phase 1：生成 `data-model.md`、`contracts/`、`quickstart.md`
   - Phase 1：通过运行 agent 脚本更新 agent context
   - 设计完成后重新评估 Constitution Check

4. **停止并汇报**：命令在 Phase 2 planning 完成后结束。输出 branch、`IMPL_PLAN` 路径以及生成的产物。

5. **检查 extension hooks**：汇报后，检查项目根目录下是否存在 `.specify/extensions.yml`。
- 先运行 `python3 .my-project/scripts/harness.py run-hook after_plan`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。
- 如果存在，读取它并查找 `hooks.after_plan` 下的条目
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

## 阶段

### Phase 0：Outline 与 Research

1. **从上方的 Technical Context 中提取未知项**：
   - 每个 `NEEDS CLARIFICATION` → 一个 research task
   - 每个 dependency → 一个 best practices task
   - 每个 integration → 一个 patterns task

2. **生成并派发 research agents**：

   ```text
   For each unknown in Technical Context:
     Task: "Research {unknown} for {feature context}"
   For each technology choice:
     Task: "Find best practices for {tech} in {domain}"
   ```

3. 在 `research.md` 中**汇总结论**，格式如下：
   - Decision: [选择了什么]
   - Rationale: [为什么这样选]
   - Alternatives considered: [还评估过哪些备选方案]

**输出**：一个已解决全部 `NEEDS CLARIFICATION` 的 `research.md`

### Phase 1：Design 与 Contracts

**前置条件：** `research.md` 已完成

1. **从 feature spec 中提取实体** → `data-model.md`：
   - Entity name, fields, relationships
   - Validation rules from requirements
   - State transitions if applicable

2. **定义接口契约**（如果项目存在外部接口）→ `/contracts/`：
   - 识别项目向用户或其他系统暴露了哪些接口
   - 记录适合该项目类型的契约格式
   - 示例：库的 public APIs、CLI 工具的命令 schema、web services 的 endpoints、解析器的 grammar、应用的 UI contracts
   - 如果项目完全是内部使用（例如 build scripts、一次性工具等），则跳过

3. **更新 Agent context**：
   - 运行 `.specify/scripts/bash/update-agent-context.sh opencode`
   - 这些脚本会识别当前使用的是哪个 AI agent
   - 更新对应的 agent-specific context 文件
   - 仅添加当前计划中新增的技术项
   - 保留标记区间之间的手工补充内容

**输出**：`data-model.md`、`/contracts/*`、`quickstart.md`、agent-specific 文件

## 关键规则

- 使用绝对路径
- 如果 gate 校验失败，或仍有未解决的 clarifications，则报 `ERROR`
