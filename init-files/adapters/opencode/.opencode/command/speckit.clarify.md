---
description: 通过最多 5 个高针对性的澄清问题识别当前功能 spec 中定义不足的部分，并将答案回写到 spec 中。
handoffs: 
  - label: 构建技术计划
    agent: speckit.plan
    prompt: 为该规格创建计划。我将使用...
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行纲要

开始澄清前先运行 `python3 .my-project/scripts/harness.py run-hook before_clarify`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。

目标：识别并减少当前功能规格中的歧义或缺失的决策点，并将澄清结果直接记录到 spec 文件中。

说明：该澄清流程应当在调用 `/speckit.plan` **之前**运行并完成。如果用户明确表示要跳过澄清（例如 exploratory spike），你可以继续，但必须警告其后续返工风险会增加。

执行步骤：

1. 在仓库根目录**只运行一次** `.specify/scripts/bash/check-prerequisites.sh --json --paths-only`（组合 `--json --paths-only` 模式 / `-Json -PathsOnly`）。解析最小 JSON 载荷字段：
   - `FEATURE_DIR`
   - `FEATURE_SPEC`
   - （可选）捕获 `IMPL_PLAN`、`TASKS`，用于后续链式流程。
   - 如果 JSON 解析失败，终止执行，并提示用户重新运行 `/speckit.specify` 或检查 feature branch 环境。
   - 对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。

2. 读取当前 spec 文件。按照以下分类体系执行结构化的歧义与覆盖度扫描。对每个类别标记状态：Clear / Partial / Missing。生成一个内部 coverage map 供后续优先级判断使用（除非最终不会提问，否则不要直接输出原始 coverage map）。

   Functional Scope & Behavior：
   - Core user goals & success criteria
   - Explicit out-of-scope declarations
   - User roles / personas differentiation

   Domain & Data Model：
   - Entities, attributes, relationships
   - Identity & uniqueness rules
   - Lifecycle/state transitions
   - Data volume / scale assumptions

   Interaction & UX Flow：
   - Critical user journeys / sequences
   - Error/empty/loading states
   - Accessibility or localization notes

   Non-Functional Quality Attributes：
   - Performance (latency, throughput targets)
   - Scalability (horizontal/vertical, limits)
   - Reliability & availability (uptime, recovery expectations)
   - Observability (logging, metrics, tracing signals)
   - Security & privacy (authN/Z, data protection, threat assumptions)
   - Compliance / regulatory constraints (if any)

   Integration & External Dependencies：
   - External services/APIs and failure modes
   - Data import/export formats
   - Protocol/versioning assumptions

   Edge Cases & Failure Handling：
   - Negative scenarios
   - Rate limiting / throttling
   - Conflict resolution (e.g., concurrent edits)

   Constraints & Tradeoffs：
   - Technical constraints (language, storage, hosting)
   - Explicit tradeoffs or rejected alternatives

   Terminology & Consistency：
   - Canonical glossary terms
   - Avoided synonyms / deprecated terms

   Completion Signals：
   - Acceptance criteria testability
   - Measurable Definition of Done style indicators

   Misc / Placeholders：
   - TODO markers / unresolved decisions
   - Ambiguous adjectives ("robust", "intuitive") lacking quantification

   对于每个状态为 Partial 或 Missing 的类别，加入一个候选澄清问题，除非：
   - 该澄清不会实质性改变实现方案或验证策略
   - 更适合延后到 planning 阶段再处理（内部记录即可）

3. 在内部生成一个带优先级的候选澄清问题队列（最多 5 个）。**不要**一次性全部输出。遵循以下约束：
    - 整个会话中最多只能提 5 个问题。
    - 每个问题必须能用以下任一种方式回答：
       - 简短的多选题（2–5 个明确且互斥的选项），或
       - 单词 / 短语回答（需明确约束：`Answer in <=5 words`）。
    - 只保留那些其答案会实质影响 architecture、data modeling、task decomposition、test design、UX behavior、operational readiness 或 compliance validation 的问题。
    - 保持类别覆盖的平衡：优先覆盖高影响、尚未解决的类别；当某个高影响问题（例如 security posture）尚未解决时，避免先问两个低影响问题。
    - 排除已经回答过的问题、琐碎的风格偏好问题，或仅属于 plan 层面的执行细节（除非它会阻碍正确性）。
    - 优先选择那些能减少下游返工风险、或能避免 acceptance tests 错位的问题。
    - 如果仍有超过 5 个未解决类别，则按 `(Impact * Uncertainty)` 启发式选出前 5 个。

4. 顺序提问循环（交互式）：
    - 每次**只展示一个问题**。
    - 对于多选题：
       - **分析所有选项**，并基于以下因素判断**最合适的选项**：
          - 该项目类型的最佳实践
          - 类似实现中的常见模式
          - 风险降低效果（security、performance、maintainability）
          - 与 spec 中可见的明确项目目标或约束是否一致
       - 在最上方突出展示你的**推荐选项**，并给出清晰理由（1-2 句话说明为何这是最佳选择）。
       - 格式为：`**Recommended:** Option [X] - <reasoning>`
       - 然后用 Markdown 表格展示全部选项：

       | Option | Description |
       |--------|-------------|
       | A | <Option A description> |
       | B | <Option B description> |
       | C | <Option C description> (add D/E as needed up to 5) |
       | Short | Provide a different short answer (<=5 words) (Include only if free-form alternative is appropriate) |

       - 表格后补充：`You can reply with the option letter (e.g., "A"), accept the recommendation by saying "yes" or "recommended", or provide your own short answer.`
    - 对于简答题（不存在有意义的离散选项时）：
       - 基于最佳实践和上下文给出你的**建议答案**。
       - 格式为：`**Suggested:** <your proposed answer> - <brief reasoning>`
       - 然后输出：`Format: Short answer (<=5 words). You can accept the suggestion by saying "yes" or "suggested", or provide your own answer.`
    - 用户回答后：
       - 如果用户回复 `yes`、`recommended` 或 `suggested`，则使用你之前给出的 recommendation/suggestion 作为答案。
       - 否则，校验该答案是否对应某个选项，或是否满足 `<=5 words` 的限制。
       - 如果有歧义，快速追问以消除歧义（仍算同一个问题，不前进到下一题）。
       - 一旦答案可接受，将其记录到工作记忆中（此时还不要写盘），然后进入下一个候选问题。
    - 在以下情况下停止继续提问：
       - 所有关键歧义已提前解决（剩余候选问题已无必要），或
       - 用户发出结束信号（`done`、`good`、`no more`），或
       - 你已经问满 5 个问题。
    - 不要提前透露后续排队的问题。
    - 如果一开始就没有有效问题，应立即说明不存在关键歧义。

5. 每次答案被接受后执行集成（增量更新方式）：
    - 维护一个内存中的 spec 表示（开始时只加载一次）以及原始文件内容。
    - 对于本次会话中第一个被集成的答案：
       - 确保存在 `## Clarifications` 章节（如果没有，则按 spec 模板要求，在最高层 contextual/overview 章节之后创建）。
       - 在其下创建当天的 `### Session YYYY-MM-DD` 子标题（如果尚不存在）。
    - 在答案被接受后，立即追加一条 bullet：`- Q: <question> → A: <final answer>`。
    - 然后立刻将该澄清应用到最合适的章节：
       - Functional ambiguity → 在 Functional Requirements 中更新或新增一个 bullet
       - User interaction / actor distinction → 在 User Stories 或 Actors 子章节（如果存在）中更新澄清后的角色、约束或场景
       - Data shape / entities → 更新 Data Model（新增 fields、types、relationships），保持原有顺序，并简洁记录新增约束
       - Non-functional constraint → 在 Success Criteria > Measurable Outcomes 中新增/修改可衡量标准（把模糊形容词转换为 metric 或明确目标）
       - Edge case / negative flow → 在 Edge Cases / Error Handling 下新增 bullet（如果模板仅提供占位，则创建对应子章节）
       - Terminology conflict → 在整个 spec 中统一术语；仅在必要时保留旧称呼，并一次性注明 `(formerly referred to as "X")`
    - 如果该澄清使之前某条模糊陈述失效，应直接替换原陈述，而不是重复追加；不要留下过时或相互矛盾的文本。
    - 每次集成后都要保存 spec 文件，以降低上下文丢失风险（atomic overwrite）。
    - 保持格式稳定：不要调整无关章节的顺序；保持标题层级不变。
    - 每次插入的澄清都应尽量简短且可测试（避免叙述性膨胀）。

6. 校验（每次写入后都执行，最后再做一次总校验）：
   - Clarifications session 中每个被接受的答案都恰好对应一条 bullet（不能重复）
   - 已提问并接受的问题总数 ≤ 5
   - 更新后的章节中，不应残留本次答案本应解决的模糊占位内容
   - 不应保留与新答案冲突的旧表述（扫描并移除已失效的备选说法）
   - Markdown 结构有效；唯一允许新增的标题为 `## Clarifications` 和 `### Session YYYY-MM-DD`
   - 术语一致性：所有更新章节统一使用同一 canonical term

7. 将更新后的 spec 写回 `FEATURE_SPEC`。

8. 报告完成情况（在提问循环结束或提前终止后）：
   - 先运行 `python3 .my-project/scripts/harness.py run-hook after_clarify`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。
   - 已提问并回答的问题数量
   - 更新后的 spec 路径
   - 被修改到的章节（列出名称）
   - Coverage summary table：列出每个 taxonomy 类别及其状态，包括 Resolved（原本是 Partial/Missing 且已处理）、Deferred（超出提问配额或更适合留到 planning 阶段）、Clear（原本就足够清晰）、Outstanding（仍为 Partial/Missing，但影响较低）
   - 如果仍存在 Outstanding 或 Deferred，建议是继续进入 `/speckit.plan`，还是稍后在 plan 之后再次运行 `/speckit.clarify`
   - 建议的下一条命令

行为规则：

- 如果没有发现有意义的歧义（或者所有潜在问题都属于低影响），回复：`No critical ambiguities detected worth formal clarification.`，并建议继续下一步。
- 如果 spec 文件缺失，提示用户先运行 `/speckit.specify`（不要在这里新建 spec）。
- 已提问总数绝不能超过 5 个（对同一问题的澄清追问不算新增问题）。
- 避免提出纯猜测式的 tech stack 问题，除非缺失这些信息会阻碍功能层面的清晰表达。
- 尊重用户的提前终止信号（`stop`、`done`、`proceed`）。
- 如果因为 coverage 已经完整而没有提任何问题，输出一个简洁的 coverage summary（所有类别均为 Clear），然后建议继续下一步。
- 如果达到配额上限，但仍有高影响类别未解决，要在 Deferred 下明确标出并说明原因。

用于优先级判断的上下文：$ARGUMENTS
