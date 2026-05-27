---
description: 根据交互式输入或已提供的原则输入创建或更新项目 constitution，并确保所有依赖模板保持同步。
handoffs: 
  - label: 构建规格说明
    agent: speckit.specify
    prompt: 基于更新后的 constitution 实现功能规格。我想构建...
---

## 用户输入

```text
$ARGUMENTS
```

继续之前，你**必须**先考虑用户输入内容（如果不为空）。

## 执行纲要

开始更新 constitution 前先运行 `python3 .my-project/scripts/harness.py run-hook before_constitution`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。

你正在更新位于 `.specify/memory/constitution.md` 的项目 constitution。该文件是一个 TEMPLATE，其中包含用方括号表示的占位 token（例如 `[PROJECT_NAME]`、`[PRINCIPLE_1_NAME]`）。你的任务是：(a) 收集或推导具体值，(b) 精确填充模板，(c) 将任何修订同步传播到相关依赖产物中。

**注意**：如果 `.specify/memory/constitution.md` 还不存在，它本应在项目初始化时由 `.specify/templates/constitution-template.md` 生成。如果缺失，请先复制模板。

按以下流程执行：

1. 读取现有的 `.specify/memory/constitution.md`。
   - 识别所有形如 `[ALL_CAPS_IDENTIFIER]` 的占位 token。
   **重要**：用户要求的原则数量可能少于或多于模板中的默认数量。如果用户明确指定了数量，就必须尊重该要求，并在遵循整体模板结构的前提下相应更新文档。

2. 为占位符收集/推导具体值：
   - 如果用户输入（对话）中已给出某个值，直接使用。
   - 否则，从仓库现有上下文中推断（README、docs、之前嵌入的 constitution 版本等）。
   - 对于治理日期：`RATIFICATION_DATE` 表示最初采纳日期（如果未知则询问或标记 TODO），`LAST_AMENDED_DATE` 表示本次若有修改则写今天，否则保留原值。
   - `CONSTITUTION_VERSION` 必须按 semantic versioning 规则递增：
     - MAJOR：不向后兼容的治理/原则删除或重定义
     - MINOR：新增原则/章节，或对现有指引做了实质性扩展
     - PATCH：澄清、措辞修正、错别字修复、非语义层面的微调
   - 如果版本提升类型不明确，先给出理由，再最终定版。

3. 起草更新后的 constitution 内容：
   - 用具体文本替换所有占位符（除非项目明确决定暂不定义某些模板槽位，否则不应残留方括号 token；若有保留，必须明确说明理由）。
   - 保持标题层级不变；注释在完成替换后可删除，除非它仍然提供必要的澄清说明。
   - 确保每个 Principle 章节都包含：简洁的名称行、概括不可协商规则的段落（或 bullet 列表），以及在不明显时补充清晰的 rationale。
   - 确保 Governance 章节列出修订流程、版本策略和合规审查预期。

4. 一致性传播检查清单（将原有 checklist 转为实际校验动作）：
   - 读取 `.specify/templates/plan-template.md`，确保其中的 `Constitution Check` 或相关规则与更新后的原则一致。
   - 读取 `.specify/templates/spec-template.md`，检查 scope/requirements 是否对齐；如果 constitution 新增/删除了强制章节或约束，则同步更新。
   - 读取 `.specify/templates/tasks-template.md`，确保任务分类能反映新增或移除的、由原则驱动的任务类型（例如 observability、versioning、testing discipline）。
   - 读取 `.specify/templates/commands/*.md` 中的每个命令文件（包括当前文件），确认在需要通用指引的地方，不再残留过时引用（例如只适用于某个 agent 的名称，如 CLAUDE）。
   - 读取任何运行时指引文档（例如 `README.md`、`docs/quickstart.md`，或存在的话 agent-specific guidance 文件），更新其中与已修改原则相关的引用。

5. 生成 Sync Impact Report（在更新后，以 HTML 注释形式前置到 constitution 文件顶部）：
   - Version change：old → new
   - 修改过的 principles 列表（如果重命名，则写 old title → new title）
   - Added sections
   - Removed sections
   - 需要更新的 templates（✅ updated / ⚠ pending），并附文件路径
   - 如果有故意延后的占位符，列出对应的 follow-up TODOs

6. 最终输出前校验：
   - No remaining unexplained bracket tokens.
   - Version line matches report.
   - Dates ISO format YYYY-MM-DD.
   - Principles are declarative, testable, and free of vague language ("should" → replace with MUST/SHOULD rationale where appropriate).

7. 将完成后的 constitution 回写到 `.specify/memory/constitution.md`（覆盖写入）。

8. 向用户输出最终摘要，内容包括：
   - 先运行 `python3 .my-project/scripts/harness.py run-hook after_constitution`。如果命令失败，停止并修复报告的 Harness blocker；不要只输出 `EXECUTE_COMMAND` 后继续。
   - New version and bump rationale.
   - Any files flagged for manual follow-up.
   - Suggested commit message (e.g., `docs: amend constitution to vX.Y.Z (principle additions + governance update)`).

格式与风格要求：

- Use Markdown headings exactly as in the template (do not demote/promote levels).
- Wrap long rationale lines to keep readability (<100 chars ideally) but do not hard enforce with awkward breaks.
- Keep a single blank line between sections.
- Avoid trailing whitespace.

如果用户只提供了部分更新（例如只修改一个原则），仍然要执行校验和版本判定步骤。

如果缺少关键信息（例如 ratification date 确实未知），插入 `TODO(<FIELD_NAME>): explanation`，并在 Sync Impact Report 的 deferred items 中列出。

不要新建模板；始终基于已有的 `.specify/memory/constitution.md` 文件进行操作。
