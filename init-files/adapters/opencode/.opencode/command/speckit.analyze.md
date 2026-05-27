---
description: 在任务生成完成后，对 spec.md、plan.md 和 tasks.md 执行不修改文件的跨产物一致性与质量分析。
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 目标

开始分析前先运行 `python3 .my-project/scripts/harness.py run-hook before_analyze`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。

在进入实现前，识别三个核心产物（`spec.md`、`plan.md`、`tasks.md`）之间的不一致、重复、歧义以及定义不足的内容。该命令只能在 `/speckit.tasks` 成功生成完整 `tasks.md` 之后运行。

## 操作约束

**严格只读**：**不要**修改任何文件。输出结构化分析报告。可以提供可选的修复建议方案，但只有在用户明确批准后，后续编辑命令才可以手动执行。

**Constitution 权威性**：在本分析范围内，项目 constitution（`.specify/memory/constitution.md`）是**不可协商**的。凡是与 constitution 冲突的问题，自动视为 CRITICAL，必须通过调整 spec、plan 或 tasks 来解决，不能弱化、重解释，或悄悄忽略该原则。如果需要修改原则本身，必须在 `/speckit.analyze` 之外，以单独且明确的 constitution 更新来完成。

## 执行步骤

### 1. 初始化分析上下文

在仓库根目录运行一次 `.specify/scripts/bash/check-prerequisites.sh --json --require-tasks --include-tasks`，并从 JSON 中解析 `FEATURE_DIR` 和 `AVAILABLE_DOCS`。据此推导绝对路径：

- SPEC = FEATURE_DIR/spec.md
- PLAN = FEATURE_DIR/plan.md
- TASKS = FEATURE_DIR/tasks.md

如果任何必需文件缺失，则报错并提示用户运行缺失的前置命令。
对于像 `I'm Groot` 这种带单引号的参数，请使用转义写法，例如 `'I'\''m Groot'`（如果可以，也可直接使用双引号：`"I'm Groot"`）。

### 2. 加载产物（渐进式披露）

从每个产物中只加载最少且必要的上下文：

**来自 spec.md：**

- Overview/Context
- Functional Requirements
- Success Criteria（可衡量结果，例如 performance、security、availability、user success、business impact）
- User Stories
- Edge Cases（如果存在）

**来自 plan.md：**

- Architecture/stack choices
- Data Model references
- Phases
- Technical constraints

**来自 tasks.md：**

- Task IDs
- Descriptions
- Phase grouping
- Parallel markers [P]
- Referenced file paths

**来自 constitution：**

- 读取 `.specify/memory/constitution.md` 以校验原则约束

### 3. 构建语义模型

创建内部表示（输出中不要包含原始产物全文）：

- **Requirements inventory**：对每个 Functional Requirement（FR-###）和 Success Criterion（SC-###）记录一个稳定键。若存在显式的 FR-/SC- 标识符，则优先用其作为主键；为提升可读性，也可额外派生 imperative-phrase slug（例如 `User can upload file` → `user-can-upload-file`）。只纳入那些需要可构建工作支撑的 Success Criteria 项（例如 load-testing infrastructure、security audit tooling），排除上线后的结果指标和业务 KPI（例如 `Reduce support tickets by 50%`）。
- **User story/action inventory**：带 acceptance criteria 的离散用户动作清单
- **Task coverage mapping**：将每个 task 映射到一个或多个 requirements 或 stories（通过关键词或显式引用模式，例如 ID 或关键短语进行推断）
- **Constitution rule set**：提取原则名称以及带 MUST/SHOULD 语义的规范陈述

### 4. 检测轮次（强调 token 效率）

聚焦高信号问题。最多输出 50 条 findings，其余内容归入 overflow summary。

#### A. 重复检测

- 识别近似重复的 requirements
- 标记表述质量较低、应合并精炼的内容

#### B. 歧义检测

- 标记缺乏可衡量标准的模糊形容词（fast、scalable、secure、intuitive、robust）
- 标记未解决的占位内容（TODO、TKTK、???、`<placeholder>` 等）

#### C. 定义不足检测

- 包含动词但缺少对象或可衡量结果的 requirements
- 与 acceptance criteria 对不齐的 user stories
- 引用了 spec/plan 中未定义文件或组件的 tasks

#### D. Constitution 对齐检查

- 任何与 MUST 原则冲突的 requirement 或 plan 元素
- constitution 中强制要求的章节或质量 gate 缺失

#### E. 覆盖缺口

- 没有关联 tasks 的 requirements
- 没有映射到 requirement/story 的 tasks
- 需要可构建工作支撑的 Success Criteria（performance、security、availability）没有在 tasks 中体现

#### F. 不一致检测

- Terminology drift（同一概念在不同文件中名称不一致）
- plan 中引用了、但 spec 中缺失的数据实体（或反过来）
- task 排序矛盾（例如 integration tasks 出现在 foundational setup tasks 之前且没有依赖说明）
- 相互冲突的 requirements（例如一处要求 Next.js，另一处却指定 Vue）

### 5. 严重级别判定

使用以下启发式规则为 findings 排优先级：

- **CRITICAL**：违反 constitution 的 MUST 原则、核心 spec 产物缺失，或某个零覆盖的 requirement 阻塞了基础功能
- **HIGH**：重复或冲突的 requirement、含糊的 security/performance 属性、不可测试的 acceptance criterion
- **MEDIUM**：Terminology drift、非功能性任务覆盖缺失、edge case 定义不足
- **LOW**：风格/措辞优化、不会影响执行顺序的轻微冗余

### 6. 生成紧凑分析报告

输出一份 Markdown 报告（不写文件），结构如下：

## Specification Analysis Report

| ID | Category | Severity | Location(s) | Summary | Recommendation |
|----|----------|----------|-------------|---------|----------------|
| A1 | Duplication | HIGH | spec.md:L120-134 | Two similar requirements ... | Merge phrasing; keep clearer version |

(Add one row per finding; generate stable IDs prefixed by category initial.)

**覆盖摘要表：**

| Requirement Key | Has Task? | Task IDs | Notes |
|-----------------|-----------|----------|-------|

**Constitution 对齐问题：**（如有）

**未映射的 Tasks：**（如有）

**指标：**

- Total Requirements
- Total Tasks
- Coverage % (requirements with >=1 task)
- Ambiguity Count
- Duplication Count
- Critical Issues Count

### 7. 给出后续动作

在报告结尾输出一个简洁的“后续动作”区块：

- If CRITICAL/HIGH issues exist: Mark analyze as blocked, return to plan/tasks remediation, then rerun analyze before `/speckit.implement`
- If only LOW/MEDIUM: User may proceed, but provide improvement suggestions
- Provide explicit command suggestions: e.g., "Run /speckit.specify with refinement", "Run /speckit.plan to adjust architecture", "Manually edit tasks.md to add coverage for 'performance-metrics'"

### 8. 提供修复建议

询问用户：`Would you like me to suggest concrete remediation edits for the top N issues?`（**不要**自动应用这些修改。）

### 9. 同步 Harness analyze 状态

根据 findings 直接运行 Harness 同步命令：若存在未解决 CRITICAL / HIGH，运行 `python3 .my-project/scripts/harness.py sync-analyze --status blocked --summary "<one-line blocker summary>"`；若足以进入实现，运行 `python3 .my-project/scripts/harness.py sync-analyze --status passed`。`speckit.harness.sync.analyze` 需要分析结论作为参数，因此不要只输出 `EXECUTE_COMMAND`。

如果状态是 blocked，不得进入 implement。先修正受影响的 spec/plan/tasks，必要时重新运行 tasks sync，然后再次运行 `/speckit.analyze`，直到 `sync-analyze --status passed`。

## 操作原则

### 上下文效率

- **Minimal high-signal tokens**: Focus on actionable findings, not exhaustive documentation
- **Progressive disclosure**: Load artifacts incrementally; don't dump all content into analysis
- **Token-efficient output**: Limit findings table to 50 rows; summarize overflow
- **Deterministic results**: Rerunning without changes should produce consistent IDs and counts

### 分析指引

- **NEVER modify files** (this is read-only analysis)
- **NEVER hallucinate missing sections** (if absent, report them accurately)
- **Prioritize constitution violations** (these are always CRITICAL)
- **Use examples over exhaustive rules** (cite specific instances, not generic patterns)
- **Report zero issues gracefully** (emit success report with coverage statistics)

## 上下文

$ARGUMENTS
