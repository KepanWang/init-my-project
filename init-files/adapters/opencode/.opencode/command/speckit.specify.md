---
description: 根据自然语言的功能描述创建或更新功能规格说明。
handoffs: 
  - label: 构建技术计划
    agent: speckit.plan
    prompt: 为该规格创建计划。我将使用...
  - label: 澄清规格需求
    agent: speckit.clarify
    prompt: 澄清规格需求
    send: true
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

     在继续执行下方 Outline 之前，先等待该 hook 命令的结果。
    ```
- 如果没有注册任何 hook，或 `.specify/extensions.yml` 不存在，则静默跳过

## 执行纲要

触发消息中，用户在 `/speckit.specify` 后输入的文本**就是**功能描述。即使下方字面上出现 `$ARGUMENTS`，也应假设你在当前对话中始终可以访问这段描述。除非用户传入的是空命令，否则不要要求用户重复输入。

基于该功能描述，按以下步骤执行：

1. **为分支生成一个简洁短名**（2-4 个词）：
   - 分析功能描述并提取最有意义的关键词
   - 生成一个能概括功能本质的 2-4 词短名
   - 尽可能使用“动作-名词”格式（例如 `add-user-auth`、`fix-payment-bug`）
   - 保留技术术语和缩写（OAuth2、API、JWT 等）
   - 保持简洁，但要足够清晰，便于一眼看出功能内容
   - 示例：
     - "I want to add user authentication" → "user-auth"
     - "Implement OAuth2 integration for the API" → "oauth2-api-integration"
     - "Create a dashboard for analytics" → "analytics-dashboard"
     - "Fix payment processing timeout bug" → "fix-payment-timeout"

2. **创建功能分支**：运行脚本并传入 `--short-name`（以及 `--json`）。在 sequential 模式下，不要传 `--number`，脚本会自动检测下一个可用编号。在 timestamp 模式下，脚本会自动生成 `YYYYMMDD-HHMMSS` 前缀：

   **分支编号模式**：运行脚本前，检查 `.specify/init-options.json` 是否存在，并读取 `branch_numbering` 的值。
   - 如果是 `"timestamp"`，则在脚本调用中加入 `--timestamp`（Bash）或 `-Timestamp`（PowerShell）
   - 如果是 `"sequential"` 或不存在，则不要添加额外参数（默认行为）

    - Bash 示例：`.specify/scripts/bash/create-new-feature.sh "$ARGUMENTS" --json --short-name "user-auth" "Add user authentication"`
   - Bash (timestamp): `.specify/scripts/bash/create-new-feature.sh "$ARGUMENTS" --json --timestamp --short-name "user-auth" "Add user authentication"`
    - PowerShell 示例：`.specify/scripts/bash/create-new-feature.sh "$ARGUMENTS" -Json -ShortName "user-auth" "Add user authentication"`
   - PowerShell (timestamp): `.specify/scripts/bash/create-new-feature.sh "$ARGUMENTS" -Json -Timestamp -ShortName "user-auth" "Add user authentication"`

   **重要**：
   - 不要传 `--number`，脚本会自动决定正确的下一个编号
   - 始终带上 JSON 参数（Bash 用 `--json`，PowerShell 用 `-Json`），以便可靠解析输出
   - 每个功能只能运行一次该脚本
   - 终端输出中会提供 JSON，请始终以它为准来获取实际内容
   - JSON 输出会包含 `BRANCH_NAME` 和 `SPEC_FILE` 路径
   - 对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）

3. 读取 `.specify/templates/spec-template.md`，了解所需章节结构。

4. 按以下执行流程处理：

    1. 从输入中解析用户描述
       如果为空：报错 `ERROR "No feature description provided"`
    2. 提取描述中的关键概念
       识别：actors、actions、data、constraints
    3. 对于不清晰的部分：
       - 基于上下文和行业标准做出有依据的合理推断
       - 仅在以下情况才使用 `[NEEDS CLARIFICATION: specific question]` 标记：
         - 该选择会显著影响功能范围或用户体验
         - 存在多种合理解释且其影响不同
         - 没有合理默认值
       - **限制：`[NEEDS CLARIFICATION]` 标记总数最多 3 个**
       - 澄清优先级按影响排序：scope > security/privacy > user experience > technical details
    4. 填写 User Scenarios & Testing 章节
       如果无法识别清晰的用户流程：报错 `ERROR "Cannot determine user scenarios"`
    5. 生成 Functional Requirements
       每条 requirement 都必须可测试
       对未明确说明的细节使用合理默认值（并在 Assumptions 章节中记录假设）
    6. 定义 Success Criteria
       产出可衡量、与技术实现无关的结果指标
       同时包含定量指标（时间、性能、容量）和定性指标（用户满意度、任务完成度）
       每条标准都必须在不依赖实现细节的情况下可验证
    7. 识别 Key Entities（如涉及数据）
    8. 返回：`SUCCESS`（规格已可进入 planning 阶段）

5. 使用模板结构将规格写入 `SPEC_FILE`，用从功能描述（arguments）中提取出的具体内容替换占位符，同时保持章节顺序和标题不变。

6. **规格质量校验**：写完初版 spec 后，按质量标准进行校验：

   a. **创建规格质量检查清单**：使用 checklist 模板结构，在 `FEATURE_DIR/checklists/requirements.md` 生成一个 checklist 文件，包含以下校验项：

      ```markdown
      # Specification Quality Checklist: [FEATURE NAME]
      
       **Purpose**: 在进入 planning 之前，验证规格的完整性与质量
       **Created**: [DATE]
      **Feature**: [Link to spec.md]
      
       ## 内容质量
      
       - [ ] 不包含实现细节（languages、frameworks、APIs）
       - [ ] 聚焦于用户价值和业务需求
       - [ ] 面向非技术干系人撰写
       - [ ] 所有必填章节均已完成
      
       ## 需求完整性
      
       - [ ] 不再残留 `[NEEDS CLARIFICATION]` 标记
       - [ ] Requirements 可测试且无歧义
       - [ ] Success criteria 可衡量
       - [ ] Success criteria 与技术实现无关（不包含实现细节）
       - [ ] 所有 acceptance scenarios 均已定义
       - [ ] 已识别 edge cases
       - [ ] scope 边界清晰
       - [ ] 已识别 dependencies 和 assumptions
      
       ## 功能就绪度
      
       - [ ] 所有 functional requirements 都有清晰的 acceptance criteria
       - [ ] User scenarios 覆盖主要流程
       - [ ] 功能满足 Success Criteria 中定义的可衡量结果
       - [ ] 规格中没有混入实现细节
      
       ## 备注
      
       - 被标记为 incomplete 的项，在执行 `/speckit.clarify` 或 `/speckit.plan` 前必须先更新 spec
      ```

   b. **执行校验**：逐项对照 checklist 审查 spec：
      - 对每一项判断其通过或失败
      - 记录发现的具体问题（引用相关 spec 片段）

   c. **处理校验结果**：

      - **如果全部通过**：将 checklist 标记为完成，并继续执行第 7 步

      - **如果有失败项（不包括 `[NEEDS CLARIFICATION]`）**：
        1. 列出失败项和具体问题
        2. 更新 spec 以修复每个问题
        3. 重新执行校验，直到全部通过（最多 3 轮）
        4. 如果 3 轮后仍未通过，在 checklist notes 中记录剩余问题并提醒用户

      - **如果仍残留 `[NEEDS CLARIFICATION]` 标记**：
        1. 从 spec 中提取全部 `[NEEDS CLARIFICATION: ...]` 标记
        2. **数量限制检查**：如果超过 3 个，只保留最关键的 3 个（按 scope/security/UX 影响排序），其余部分用合理推断补齐
        3. 对每个需要澄清的问题（最多 3 个），按以下格式向用户展示选项：

           ```markdown
           ## Question [N]: [Topic]
           
            **Context**: [引用相关 spec 片段]
           
            **What we need to know**: [来自 NEEDS CLARIFICATION 标记的具体问题]
           
            **Suggested Answers**:
           
            | Option | Answer | Implications |
            |--------|--------|--------------|
            | A      | [第一个建议答案] | [这对功能意味着什么] |
            | B      | [第二个建议答案] | [这对功能意味着什么] |
            | C      | [第三个建议答案] | [这对功能意味着什么] |
            | Custom | 提供你自己的答案 | [说明如何提供自定义输入] |
           
            **Your choice**: _[等待用户回复]_
           ```

        4. **关键要求 - 表格格式**：确保 markdown 表格格式正确：
           - 使用一致的空格并对齐竖线
           - 每个单元格内容两侧都要保留空格：使用 `| Content |`，不要写成 `|Content|`
           - 表头分隔线至少包含 3 个短横线：`|--------|`
           - 确认表格在 markdown 预览中渲染正常
        5. 问题按顺序编号（Q1、Q2、Q3，最多 3 个）
        6. 先一次性展示所有问题，再等待回复
        7. 等待用户一次性回复所有问题的选择（例如：`Q1: A, Q2: Custom - [details], Q3: B`）
        8. 用用户选择或提供的答案替换 spec 中对应的 `[NEEDS CLARIFICATION]` 标记
        9. 所有澄清解决后，重新执行校验

   d. **更新 Checklist**：每轮校验后，用当前的通过/失败状态更新 checklist 文件

7. 报告完成情况，输出 branch name、spec file 路径、checklist 结果，以及是否已准备好进入下一阶段（`/speckit.clarify` 或 `/speckit.plan`）。

8. **检查 extension hooks**：在报告完成后，检查项目根目录下是否存在 `.specify/extensions.yml`。
   - 先运行 `python3 .my-project/scripts/harness.py run-hook after_specify`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。
   - 如果存在，读取它并查找 `hooks.after_specify` 下的条目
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

**注意：** 该脚本会先创建并切换到新分支，并在写入前初始化 spec 文件。

## 快速指引

- 聚焦用户需要**什么**以及**为什么需要**。
- 避免描述如何实现（不要写 tech stack、APIs、code structure）。
- 面向业务干系人撰写，而不是面向开发者。
- **不要**在 spec 内嵌任何 checklist。checklist 应由单独命令生成。

### 章节要求

- **Mandatory sections**：每个功能都必须填写完成
- **Optional sections**：仅在与该功能相关时才保留
- 如果某个章节不适用，直接删除该章节（不要保留为 `N/A`）

### 面向 AI 生成的要求

当你根据用户输入创建该 spec 时：

1. **做出有依据的合理推断**：利用上下文、行业标准和常见模式补全缺失信息
2. **记录假设**：将合理默认值写入 Assumptions 章节
3. **限制澄清数量**：最多使用 3 个 `[NEEDS CLARIFICATION]` 标记，并且只在以下关键决策上使用：
   - 会显著影响功能范围或用户体验
   - 存在多种合理解释且影响不同
   - 缺乏合理默认值
4. **澄清优先级**：scope > security/privacy > user experience > technical details
5. **像测试人员一样思考**：任何含糊的 requirement 都应在 “testable and unambiguous” 检查项中判定失败
6. **常见需要澄清的领域**（仅在确实没有合理默认值时）：
   - 功能范围和边界（是否包含/排除特定 use case）
   - 用户类型和权限（当可能存在多种相互冲突的解释时）
   - 安全/合规要求（当具有法律或财务影响时）

**合理默认值示例**（这些通常不必追问）：

- Data retention：采用该领域的行业通行做法
- Performance targets：除非另有说明，否则采用标准 web/mobile app 的常规预期
- Error handling：提供用户友好的提示，并具备合理 fallback
- Authentication method：web app 默认使用标准 session-based 或 OAuth2
- Integration patterns：采用适合项目类型的常见模式（例如 web services 用 REST/GraphQL，库用 function calls，工具用 CLI args 等）

### Success Criteria 编写指引

Success criteria 必须满足：

1. **可衡量**：包含明确指标（时间、百分比、数量、比率）
2. **与技术无关**：不提 frameworks、languages、databases 或 tools
3. **以用户为中心**：从用户/业务视角描述结果，而不是系统内部机制
4. **可验证**：无需了解实现细节即可测试/验证

**好的示例**：

- "Users can complete checkout in under 3 minutes"
- "System supports 10,000 concurrent users"
- "95% of searches return results in under 1 second"
- "Task completion rate improves by 40%"

**不好的示例**（过度聚焦实现）：

- "API response time is under 200ms" (too technical, use "Users see results instantly")
- "Database can handle 1000 TPS" (implementation detail, use user-facing metric)
- "React components render efficiently" (framework-specific)
- "Redis cache hit rate above 80%" (technology-specific)
