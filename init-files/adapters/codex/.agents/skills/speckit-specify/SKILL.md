---
name: "speckit-specify"
description: "根据自然语言的功能描述创建或更新功能规格说明。"
compatibility: "Requires spec-kit project structure with .specify/ directory"
metadata:
  author: "github-spec-kit"
  source: "templates/commands/specify.md"
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行前检查

先运行 `python3 .my-project/scripts/harness.py run-hook before_specify`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。

**检查 extension hooks（在生成规格之前）**：
- 检查项目根目录下是否存在 `.specify/extensions.yml`
- 如果存在，读取它并查找 `hooks.before_specify` 下的条目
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

触发消息中，用户在 `/speckit-specify` 后输入的文本**就是**功能描述。即使下方字面上出现 `$ARGUMENTS`，也应假设你在当前对话中始终可以访问这段描述。除非用户传入的是空命令，否则不要要求用户重复输入。

基于该功能描述，按以下步骤执行：

1. **生成简洁短名**（2-4 个词）用于标识该功能：
   - 分析功能描述并提取最有意义的关键词
   - 尽量使用“动作-名词”格式（例如 `add-user-auth`、`fix-payment-bug`）
   - 保留技术术语和缩写（OAuth2、API、JWT 等）

2. **分支创建**（可选，通过 hook）：
   - 如果上面的 `before_specify` hook 成功执行，它会创建/切换 git 分支，并输出包含 `BRANCH_NAME` 和 `FEATURE_NUM` 的 JSON。记录这些值供参考，但**不要**让分支名决定 spec 目录名。
   - 如果用户显式提供 `GIT_BRANCH_NAME`，应将其透传给 hook，使分支脚本精确使用该值。

3. **创建 spec 功能目录**：
   - 默认在 `specs/` 下创建，除非用户显式提供 `SPECIFY_FEATURE_DIRECTORY`
   - 若未提供，则根据 `.specify/init-options.json` 中的 `branch_numbering` 自动生成目录名：
     - `timestamp`：使用 `YYYYMMDD-HHMMSS`
     - `sequential` 或缺失：扫描 `specs/` 后使用下一个可用的 3 位编号 `NNN`
   - 目录名格式：`<prefix>-<short-name>`，例如 `003-user-auth`
   - 设置 `SPECIFY_FEATURE_DIRECTORY` 为 `specs/<directory-name>`
   - 创建目录并将 `.specify/templates/spec-template.md` 复制为 `SPECIFY_FEATURE_DIRECTORY/spec.md`
   - 设置 `SPEC_FILE` 为 `SPECIFY_FEATURE_DIRECTORY/spec.md`
   - 将解析后的路径写入 `.specify/feature.json`：

     ```json
     {
       "feature_directory": "<resolved feature dir>"
     }
     ```

   - 必须写入真实目录值，而不是字面量 `SPECIFY_FEATURE_DIRECTORY`

   **重要**：
   - 每次 `/speckit-specify` 只能创建一个 feature
   - spec 目录名与 git 分支名彼此独立
   - spec 目录和文件永远由本命令创建，不由 hook 创建

4. 读取 `.specify/templates/spec-template.md`，理解所需章节。

5. 按以下流程执行：
   1. 从参数中解析用户描述；若为空则报错 `ERROR "No feature description provided"`
   2. 提取关键概念：actors、actions、data、constraints
   3. 对不清晰的地方：
      - 基于上下文和行业标准做出有依据的合理推断
      - 仅在确实影响范围、用户体验或不存在合理默认值时使用 `[NEEDS CLARIFICATION: specific question]`
      - **总数最多 3 个**
      - 优先级顺序：scope > security/privacy > user experience > technical details
   4. 填写 User Scenarios & Testing；若无法识别清晰用户流程则报错 `ERROR "Cannot determine user scenarios"`
   5. 生成功能需求；每条 requirement 都必须可测试
   6. 定义 Success Criteria；要求可衡量、与实现无关、可验证
   7. 若涉及数据，识别 Key Entities
   8. 返回 `SUCCESS`，表示 spec 可进入 planning

6. 按模板结构将规格写入 `SPEC_FILE`，用功能描述中的具体内容替换占位符，并保持章节顺序与标题不变。

7. **规格质量校验**：写完初版 spec 后继续执行：
   - 在 `SPECIFY_FEATURE_DIRECTORY/checklists/requirements.md` 创建规格质量 checklist
   - 逐项校验 spec，记录失败项与引用片段
   - 若存在失败项（不含 `[NEEDS CLARIFICATION]`），更新 spec 并重复校验，最多 3 轮
   - 若仍残留 `[NEEDS CLARIFICATION]`：
     1. 提取全部标记
     2. 若超过 3 个，只保留最关键的 3 个
     3. 按规定格式向用户展示问题与选项表
     4. 确保 Markdown 表格格式正确
     5. 问题编号为 Q1、Q2、Q3
     6. 一次性展示全部问题后等待回复
     7. 用用户选择替换对应标记
     8. 完成后重新校验
   - 每轮校验后，都要更新 checklist 文件中的通过/失败状态

8. 向用户汇报完成情况，包含：
   - `SPECIFY_FEATURE_DIRECTORY`
   - `SPEC_FILE`
   - checklist 结果摘要
   - 是否已准备好进入下一阶段（`/speckit-clarify` 或 `/speckit-plan`）

9. **检查 extension hooks**：汇报后先运行 `python3 .my-project/scripts/harness.py run-hook after_specify`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。再按需要汇报其他非 Harness hook。

**注意：** 本命令会创建 spec 目录、写入 spec 文件，并将 feature 路径持久化到 `.specify/feature.json`。

## 快速指引

- 聚焦用户需要**什么**以及**为什么需要**
- 避免描述如何实现（不要写 tech stack、APIs、code structure）
- 面向业务干系人撰写，而不是面向开发者
- **不要**在 spec 内嵌 checklist；checklist 应由单独命令生成
