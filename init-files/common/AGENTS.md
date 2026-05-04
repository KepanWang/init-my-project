# AGENTS.md

Spec Kit + exported scaffolding + workflows 管理 AI 开发。

## 事实源优先级

用户指令 > feature `spec.md` > `plan.md` > `tasks.md` > `progress.md`/`handoff.md` > `.specify/memory/constitution.md` > `AGENTS.md` > 项目状态文件 > `memory-bank/` > 工具命令/skill。  
项目状态文件=`PROJECT.md`/`DECISIONS.md`/`TASKS.jsonl`/`SESSION_SUMMARY.md`。  
仅用于冲突裁决；按任务渐进读取。无法判断时停止询问。

## 核心规则

- 无 `spec.md`、`plan.md`、`tasks.md`，不要自主实现非轻量 feature。
- Discovery / office-hours / 聊天记录只是草稿，不是实现依据。
- `/plan-prep` 用于在 `/speckit.plan` 前整理技术计划输入。
- 实现按 `tasks.md`，验证用 `./scripts/validate.sh` 或相关命令。
- 不要完成一个 task 就停；继续当前范围后续任务，直到完成或触发 stop condition。
- 不要跳过测试、删除测试、削弱断言。
- 不要实现 `spec.md` 之外的功能。
- 长 session、反复失败、阶段切换时执行 `/session-check`，必要时 `/handoff`。

## 按需 workflow

- 只读当前环节需要的 `workflows/*.md`：discovery、spec-prep、plan-prep、autopilot、session-check、handoff、review、qa、retro、update-memory。

## Stop conditions

新增依赖、改认证/权限/API、破坏性 DB、删数据或 migration、改 secrets、production 部署、超出 spec、同一验证失败 3 次、需业务决策时，停止询问。

## 完成标准

required tasks 完成；验收满足；validation 通过或说明无法运行；更新 `progress.md`/`handoff.md`；收尾写 `final-report.md`。
