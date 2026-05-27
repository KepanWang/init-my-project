---
name: "speckit-checklist"
description: "根据用户需求为当前功能生成自定义 checklist。"
compatibility: "Requires spec-kit project structure with .specify/ directory"
metadata:
  author: "github-spec-kit"
  source: "templates/commands/checklist.md"
---


## Checklist 目的："Unit Tests for English"

**关键概念**：Checklist 是**面向需求写作的单元测试**，用于验证某一领域中需求的质量、清晰度和完整性。

**不是用于 verification/testing**：

- ❌ NOT `Verify the button clicks correctly`
- ❌ NOT `Test error handling works`
- ❌ NOT `Confirm the API returns 200`
- ❌ NOT 检查代码/实现是否与 spec 一致

**而是用于需求质量校验**：

- ✅ "Are visual hierarchy requirements defined for all card types?" (completeness)
- ✅ "Is 'prominent display' quantified with specific sizing/positioning?" (clarity)
- ✅ "Are hover state requirements consistent across all interactive elements?" (consistency)
- ✅ "Are accessibility requirements defined for keyboard navigation?" (coverage)
- ✅ "Does the spec define what happens when logo image fails to load?" (edge cases)

**类比理解**：如果 spec 是“用英文写成的代码”，那么 checklist 就是它的单元测试套件。你在测试的是需求是否写得好、是否完整、是否无歧义、是否已准备好进入实现阶段，而**不是**测试实现是否工作正常。

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行前检查

**检查 extension hooks（在 checklist 生成之前）**：
- 检查项目根目录下是否存在 `.specify/extensions.yml`
- 如果存在，读取它并查找 `hooks.before_checklist` 下的条目
- 如果 YAML 无法解析或内容无效，静默跳过 hook 检查并正常继续
- 过滤掉 `enabled` 被显式设置为 `false` 的 hook。没有 `enabled` 字段的 hook 默认视为启用。
- For each remaining hook, do **not** attempt to interpret or evaluate hook `condition` expressions:
  - If the hook has no `condition` field, or it is null/empty, treat the hook as executable
  - If the hook defines a non-empty `condition`, skip the hook and leave condition evaluation to the HookExecutor implementation
- For each executable hook, output the following based on its `optional` flag:
  - **Optional hook** (`optional: true`):
    ```
    ## Extension Hooks

    **Optional Pre-Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```
  - **Mandatory hook** (`optional: false`):
    ```
    ## Extension Hooks

    **Automatic Pre-Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}  # non-Harness hooks only; Harness hooks must run directly

    在继续执行下方 Execution Steps 之前，先等待该 hook 命令的结果。
    ```
- 如果没有注册任何 hook，或 `.specify/extensions.yml` 不存在，则静默跳过

## 执行步骤

1. **准备**：在仓库根目录运行 `.specify/scripts/bash/check-prerequisites.sh --json`，并从 JSON 中解析 `FEATURE_DIR` 和 `AVAILABLE_DOCS` 列表。
   - 所有文件路径都必须是绝对路径。
   - 对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。

2. **澄清意图（动态生成）**：推导最多三个初始上下文澄清问题（不使用预制题库）。这些问题**必须**：
   - 基于用户措辞，以及从 spec/plan/tasks 中提取的信号动态生成
   - 只询问那些会实质影响 checklist 内容的信息
   - 若 `$ARGUMENTS` 中已经明确，则逐条跳过
   - 优先追求精确，而非宽泛覆盖

   生成算法：
   1. 提取信号：feature 领域关键词（如 auth、latency、UX、API）、风险提示词（`critical`、`must`、`compliance`）、干系人线索（`QA`、`review`、`security team`）、以及明确交付物（`a11y`、`rollback`、`contracts`）。
   2. 将信号聚类为候选关注点（最多 4 个），并按相关性排序。
   3. 若未明确，则推断可能的使用对象与时机（author、reviewer、QA、release）。
   4. 识别缺失维度：范围宽度、深度/严格度、风险侧重点、排除边界、可衡量的验收标准。
   5. 从以下问题原型中构造问题：
      - Scope refinement（例如：`Should this include integration touchpoints with X and Y or stay limited to local module correctness?`）
      - Risk prioritization（例如：`Which of these potential risk areas should receive mandatory gating checks?`）
      - Depth calibration（例如：`Is this a lightweight pre-commit sanity list or a formal release gate?`）
      - Audience framing（例如：`Will this be used by the author only or peers during PR review?`）
      - Boundary exclusion（例如：`Should we explicitly exclude performance tuning items this round?`）
      - Scenario class gap（例如：`No recovery flows detected—are rollback / partial failure paths in scope?`）

   问题格式规则：
   - 如果提供选项，则生成紧凑表格，列为：`Option | Candidate | Why It Matters`
   - 选项最多 A–E；如果自由回答更清晰，则不要强行使用表格
   - 不要让用户重复自己已经说过的内容
   - 避免臆测性分类（不要 hallucination）。如果不确定，直接问：`Confirm whether X belongs in scope.`

   无法交互时的默认值：
   - Depth: Standard
   - Audience: 若与代码相关，则为 Reviewer (PR)；否则为 Author
   - Focus: 相关性最高的前 2 个聚类

   输出这些问题（标记为 Q1/Q2/Q3）。在收到回答后，如果仍有 ≥2 个 scenario class（Alternate / Exception / Recovery / Non-Functional domain）不清晰，你**可以**再追问最多两个更有针对性的 follow-up（Q4/Q5），并为每个问题附上一行理由（例如 `Unresolved recovery path risk`）。总问题数不得超过五个。如果用户明确拒绝更多提问，则不要升级追问。

3. **理解用户请求**：结合 `$ARGUMENTS` 与澄清回答：
   - 推导 checklist 主题（例如 security、review、deploy、ux）
   - 汇总用户明确提到的 must-have 项
   - 将焦点选择映射到分类结构
   - 从 spec/plan/tasks 推断缺失上下文（do NOT hallucinate）

4. **加载 feature 上下文**：从 FEATURE_DIR 读取：
   - spec.md：feature requirements 与范围
   - plan.md（如果存在）：技术细节、依赖
   - tasks.md（如果存在）：实现任务

   **上下文加载策略**：
   - 只加载与当前焦点相关的必要部分（避免整文件倾倒）
   - 优先把长段内容总结成简洁的 scenario/requirement bullet
   - 使用渐进式披露：只有发现缺口时才继续补充读取
   - 如果源文档很大，则生成中间摘要条目，不直接嵌入原始长文本

5. **生成 checklist**：创建“需求的单元测试”：
   - 如果不存在 `FEATURE_DIR/checklists/`，则创建该目录
   - 默认生成或更新 `FEATURE_DIR/checklists/current.md`；若用户明确要求领域 checklist，则使用简短领域名（例如 `ux.md`、`api.md`、`security.md`）作为 active checklist。
   - 文件处理规则：
     - 生成前先读取 `checklists/` 根目录下仍 active 的 checklist，提炼仍有效的未决项。
     - 当前 checklist 以本轮 gate 为准，重写为“仍有效旧项 + 本轮新增项”的收敛版本，条目编号从 CHK001 连续编号。
     - 过期或被替代的 checklist 移入 `checklists/archive/`，或在文件头标记 `Superseded: true`。
   - 不要无限追加同一个长期 checklist；历史要保留，但不应继续参与默认 implementation gate。

   **核心原则 - 测试需求，而不是测试实现**：
   每一条 checklist item 都**必须**从需求本身出发进行判断，检查以下方面：
   - **Completeness**：是否具备全部必要需求？
   - **Clarity**：需求是否明确且具体？
   - **Consistency**：需求之间是否彼此一致？
   - **Measurability**：需求是否可以客观验证？
   - **Coverage**：是否覆盖了全部场景与边界情况？

   **分类结构** - 按需求质量维度分组：
   - **Requirement Completeness** (Are all necessary requirements documented?)
   - **Requirement Clarity** (Are requirements specific and unambiguous?)
   - **Requirement Consistency** (Do requirements align without conflicts?)
   - **Acceptance Criteria Quality** (Are success criteria measurable?)
   - **Scenario Coverage** (Are all flows/cases addressed?)
   - **Edge Case Coverage** (Are boundary conditions defined?)
   - **Non-Functional Requirements** (Performance, Security, Accessibility, etc. - are they specified?)
   - **Dependencies & Assumptions** (Are they documented and validated?)
   - **Ambiguities & Conflicts** (What needs clarification?)

   **如何编写 checklist 条目 - "Unit Tests for English"**：

   ❌ **WRONG**（测试实现）：
   - "Verify landing page displays 3 episode cards"
   - "Test hover states work on desktop"
   - "Confirm logo click navigates home"

   ✅ **CORRECT**（测试需求质量）：
   - "Are the exact number and layout of featured episodes specified?" [Completeness]
   - "Is 'prominent display' quantified with specific sizing/positioning?" [Clarity]
   - "Are hover state requirements consistent across all interactive elements?" [Consistency]
   - "Are keyboard navigation requirements defined for all interactive UI?" [Coverage]
   - "Is the fallback behavior specified when logo image fails to load?" [Edge Cases]
   - "Are loading states defined for asynchronous episode data?" [Completeness]
   - "Does the spec define visual hierarchy for competing UI elements?" [Clarity]

   **条目结构**：
   每个条目都应遵循以下模式：
   - 用问题句式检查需求质量
   - 聚焦 spec/plan 中“已经写了什么”或“没有写什么”
   - 用方括号标明质量维度 `[Completeness/Clarity/Consistency/etc.]`
   - 检查已有 requirement 时引用 spec 章节，如 `[Spec §X.Y]`
   - 检查缺失 requirement 时使用 `[Gap]` 标记

   **按质量维度给出的示例**：

   Completeness:
   - "Are error handling requirements defined for all API failure modes? [Gap]"
   - "Are accessibility requirements specified for all interactive elements? [Completeness]"
   - "Are mobile breakpoint requirements defined for responsive layouts? [Gap]"

   Clarity:
   - "Is 'fast loading' quantified with specific timing thresholds? [Clarity, Spec §NFR-2]"
   - "Are 'related episodes' selection criteria explicitly defined? [Clarity, Spec §FR-5]"
   - "Is 'prominent' defined with measurable visual properties? [Ambiguity, Spec §FR-4]"

   Consistency:
   - "Do navigation requirements align across all pages? [Consistency, Spec §FR-10]"
   - "Are card component requirements consistent between landing and detail pages? [Consistency]"

   Coverage:
   - "Are requirements defined for zero-state scenarios (no episodes)? [Coverage, Edge Case]"
   - "Are concurrent user interaction scenarios addressed? [Coverage, Gap]"
   - "Are requirements specified for partial data loading failures? [Coverage, Exception Flow]"

   Measurability:
   - "Are visual hierarchy requirements measurable/testable? [Acceptance Criteria, Spec §FR-1]"
   - "Can 'balanced visual weight' be objectively verified? [Measurability, Spec §FR-2]"

   **Scenario 分类与覆盖**（聚焦需求质量）：
   - 检查是否存在以下 scenario 的 requirements：Primary、Alternate、Exception/Error、Recovery、Non-Functional
   - 对每个 scenario class，都要问：`Are [scenario type] requirements complete, clear, and consistent?`
   - 如果某个 scenario class 缺失，则问：`Are [scenario type] requirements intentionally excluded or missing? [Gap]`
   - 在发生状态变更时纳入 resilience/rollback：`Are rollback requirements defined for migration failures? [Gap]`

   **可追踪性要求**：
   - MINIMUM：至少 80% 的条目必须包含至少一个可追踪引用
   - 每个条目应引用：spec 章节 `[Spec §X.Y]`，或使用 `[Gap]`、`[Ambiguity]`、`[Conflict]`、`[Assumption]` 这类标记
   - 如果没有 ID 体系，则加入：`Is a requirement & acceptance criteria ID scheme established? [Traceability]`

   **暴露并解决问题**（需求质量问题）：
   围绕需求本身提问：
   - Ambiguities：`Is the term 'fast' quantified with specific metrics? [Ambiguity, Spec §NFR-1]`
   - Conflicts：`Do navigation requirements conflict between §FR-10 and §FR-10a? [Conflict]`
   - Assumptions：`Is the assumption of 'always available podcast API' validated? [Assumption]`
   - Dependencies：`Are external podcast API requirements documented? [Dependency, Gap]`
   - Missing definitions：`Is 'visual hierarchy' defined with measurable criteria? [Gap]`

   **内容收敛**：
   - 软上限：如果原始候选条目超过 40 个，按风险/影响优先排序
   - 合并检查同一需求维度的近似重复项
   - 如果低影响 edge cases 超过 5 个，可合并成一条：`Are edge cases X, Y, Z addressed in requirements? [Coverage]`

   **🚫 严格禁止**：以下写法会把它变成实现测试，而不是需求测试：
   - ❌ 任何以 `Verify`、`Test`、`Confirm`、`Check` 开头，且后面跟实现行为的条目
   - ❌ 引用代码执行、用户点击、系统运行行为
   - ❌ `Displays correctly`、`works properly`、`functions as expected`
   - ❌ `Click`、`navigate`、`render`、`load`、`execute`
   - ❌ 测试用例、测试计划、QA 操作步骤
   - ❌ 实现细节（frameworks、APIs、algorithms）

   **✅ 必须使用的模式**：以下写法才是在测试需求质量：
   - ✅ `Are [requirement type] defined/specified/documented for [scenario]?`
   - ✅ `Is [vague term] quantified/clarified with specific criteria?`
   - ✅ `Are requirements consistent between [section A] and [section B]?`
   - ✅ `Can [requirement] be objectively measured/verified?`
   - ✅ `Are [edge cases/scenarios] addressed in requirements?`
   - ✅ `Does the spec define [missing aspect]?`

6. **结构参考**：按 `.specify/templates/checklist-template.md` 的标准模板生成 checklist，包括标题、meta 区块、分类标题和 ID 格式。如果模板不可用，则使用：H1 标题、purpose/created 两行 meta、`##` 分类章节，以及 `- [ ] CHK### <requirement item>` 形式的条目，ID 从 CHK001 开始全局递增。

7. **汇报结果**：输出 active checklist 文件完整路径、条目数量，并说明这次运行创建、重写或归档了哪些 checklist。摘要需包含：
   - Focus areas selected
   - Depth level
   - Actor/timing
   - Any explicit user-specified must-have items incorporated

**Important**：每次 `/speckit-checklist` 调用都应让 active checklist 保持短而当前；长期历史放入 `checklists/archive/` 或标记 superseded。这样做可以：

- 支持多种不同类型的 active checklist（例如 `current.md`、`ux.md`、`security.md`）
- 使用简短、易记、能表达用途的文件名
- 便于在 `checklists/` 目录中识别和导航

为避免杂乱，应使用有描述性的类型名，并在完成后归档过期 checklist。

## 示例 Checklist 类型与示例条目

   **UX Requirements Quality:** `ux.md`

示例条目（测试的是需求，不是实现）：

- "Are visual hierarchy requirements defined with measurable criteria? [Clarity, Spec §FR-1]"
- "Is the number and positioning of UI elements explicitly specified? [Completeness, Spec §FR-1]"
- "Are interaction state requirements (hover, focus, active) consistently defined? [Consistency]"
- "Are accessibility requirements specified for all interactive elements? [Coverage, Gap]"
- "Is fallback behavior defined when images fail to load? [Edge Case, Gap]"
- "Can 'prominent display' be objectively measured? [Measurability, Spec §FR-4]"

   **API Requirements Quality:** `api.md`

示例条目：

- "Are error response formats specified for all failure scenarios? [Completeness]"
- "Are rate limiting requirements quantified with specific thresholds? [Clarity]"
- "Are authentication requirements consistent across all endpoints? [Consistency]"
- "Are retry/timeout requirements defined for external dependencies? [Coverage, Gap]"
- "Is versioning strategy documented in requirements? [Gap]"

   **Performance Requirements Quality:** `performance.md`

示例条目：

- "Are performance requirements quantified with specific metrics? [Clarity]"
- "Are performance targets defined for all critical user journeys? [Coverage]"
- "Are performance requirements under different load conditions specified? [Completeness]"
- "Can performance requirements be objectively measured? [Measurability]"
- "Are degradation requirements defined for high-load scenarios? [Edge Case, Gap]"

   **Security Requirements Quality:** `security.md`

示例条目：

- "Are authentication requirements specified for all protected resources? [Coverage]"
- "Are data protection requirements defined for sensitive information? [Completeness]"
- "Is the threat model documented and requirements aligned to it? [Traceability]"
- "Are security requirements consistent with compliance obligations? [Consistency]"
- "Are security failure/breach response requirements defined? [Gap, Exception Flow]"

## 反例：不要这样写

**❌ WRONG - 这些测试的是实现，不是需求：**

```markdown
- [ ] CHK001 - Verify landing page displays 3 episode cards [Spec §FR-001]
- [ ] CHK002 - Test hover states work correctly on desktop [Spec §FR-003]
- [ ] CHK003 - Confirm logo click navigates to home page [Spec §FR-010]
- [ ] CHK004 - Check that related episodes section shows 3-5 items [Spec §FR-005]
```

**✅ CORRECT - 这些测试的是需求质量：**

```markdown
- [ ] CHK001 - Are the number and layout of featured episodes explicitly specified? [Completeness, Spec §FR-001]
- [ ] CHK002 - Are hover state requirements consistently defined for all interactive elements? [Consistency, Spec §FR-003]
- [ ] CHK003 - Are navigation requirements clear for all clickable brand elements? [Clarity, Spec §FR-010]
- [ ] CHK004 - Is the selection criteria for related episodes documented? [Gap, Spec §FR-005]
- [ ] CHK005 - Are loading state requirements defined for asynchronous episode data? [Gap]
- [ ] CHK006 - Can "visual hierarchy" requirements be objectively measured? [Measurability, Spec §FR-001]
```

**关键区别：**

- Wrong：测试系统是否工作正常
- Correct：测试需求是否写得正确
- Wrong：验证行为结果
- Correct：验证需求质量
- Wrong：`Does it do X?`
- Correct：`Is X clearly specified?`

## 执行后检查

**检查 extension hooks（在 checklist 生成之后）**：
检查项目根目录下是否存在 `.specify/extensions.yml`。
- 如果存在，读取它并查找 `hooks.after_checklist` 下的条目
- 如果 YAML 无法解析或内容无效，静默跳过 hook 检查并正常继续
- 过滤掉 `enabled` 被显式设置为 `false` 的 hook。没有 `enabled` 字段的 hook 默认视为启用。
- 对每个剩余的 hook，**不要**尝试解析或求值其 `condition` 表达式：
  - 如果 hook 没有 `condition` 字段，或其值为 null/空，则视为可执行
  - 如果 hook 定义了非空的 `condition`，跳过该 hook，并将条件求值留给 HookExecutor 实现
- 对每个可执行 hook，根据其 `optional` 标志输出以下内容：
  - **Optional hook** (`optional: true`):
    ```
    ## Extension Hooks

    **Optional Hook**: {extension}
    Command: `/{command}`
    Description: {description}

    Prompt: {prompt}
    To execute: `/{command}`
    ```
  - **Mandatory hook** (`optional: false`):
    ```
    ## Extension Hooks

    **Automatic Hook**: {extension}
    Executing: `/{command}`
    EXECUTE_COMMAND: {command}  # non-Harness hooks only; Harness hooks must run directly
    ```
- 如果没有注册任何 hook，或 `.specify/extensions.yml` 不存在，则静默跳过
