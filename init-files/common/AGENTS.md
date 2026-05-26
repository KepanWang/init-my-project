# AGENTS.md

Harness V2 管理 Spec Kit + exported scaffolding + durable project facts。

## Read Set

默认最多读取 5 个治理工件：`AGENTS.md`、`.harness/state.json`、当前 feature 主文档、`PROJECT.md` 或 `RUNBOOK.md` 摘要、最近一次 `SESSION_SUMMARY.md` 摘要。  
`memory-bank/lessons-learned.md` 只在 `.harness/state.json` 标记需要经验检索时再读。

## 事实源优先级

用户指令 > 当前 feature `spec.md` > `plan.md` > `tasks.md` > `progress.md`/`handoff.md` > `.specify/memory/constitution.md` > `AGENTS.md` > `.harness/state.json` > `PROJECT.md`/`DECISIONS.md`/`TASKS.jsonl`/`SESSION_SUMMARY.md` > `RUNBOOK.md` > `memory-bank/lessons-learned.md` > 工具命令或 skill。

## 多角色模型

- `AGENTS.md` 只定义共享治理规则，不定义固定角色人格或岗位使命。
- 若项目导出了 `docs/roles/*.md`，只有在当前会话被明确分配到对应角色时才读取相应角色章程。
- 角色章程可以补充职责分工，但不能覆盖本文件中的事实源优先级、停止条件或持久事实规则。

## 核心规则

- 无 `spec.md`、`plan.md`、`tasks.md` 时，不要自主实现非轻量 feature。
- 进入 `specify / clarify / plan / tasks / analyze` 等 Spec Kit 阶段时，必须使用当前 profile 提供的对应命令或 skill；不要用普通 planning 或临时 task list 替代阶段 workflow。
- Discovery 结果必须写入 `.harness/intake/discovery.md`，并通过 `python3 scripts/harness.py ensure-discovery` 同步到 `PROJECT.md`。
- 实现以 `tasks.md` 为准；验证默认使用 `./scripts/validate.sh`。
- 当调研、排障、实现或复盘形成了项目内可复用的方法、避坑或命令序列时，先把摘要写入 `memory-bank/lessons-learned.md`；若当前 profile 支持项目内 skill，再同步提升为本地 skill。
- 只有可反复复用、可操作的经验才提升为 skill；一次性事实、单次事故记录或临时 workaround 只写 lessons / summary，不单独建 skill。
- 优先更新已有本地 skill，不要为相似经验不断新建重复 skill。
- 面向人的治理文档、角色章程、派工单模板和启动提示默认使用中文；只有命令、路径、协议字段或外部接口要求时才保留英文。
- 自动维护的 Markdown 只改 `HARNESS` 受控区块；自由笔记区留给人工记录。
- `AGENTS.md` 永不自动改写；稳定规则只能先进入 review/proposal。
- 不要跳过测试、删除测试、削弱断言，或实现 `spec.md` 之外的功能。

## Stop Conditions

新增依赖、改认证/权限/API、破坏性 DB/migration、改 secrets、production 部署、超出 spec、同一验证失败 3 次、需业务决策时，停止并询问。

## 完成标准

required tasks 完成；验证通过或明确说明无法运行；`progress.md`/`handoff.md`/`SESSION_SUMMARY.md` 已同步；`python3 scripts/harness.py closeout` 已完成。
