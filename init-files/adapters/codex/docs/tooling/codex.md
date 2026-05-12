# Codex 使用说明

此说明只会随 `codex` / `codex-full` profile 导出。`init-my-project` 的默认 profile 仍是 `opencode`，所以在 Codex 环境中必须显式选择 `codex` 或 `codex-full`。

## 核心约定

- 在 Codex 里，`speckit-*` 是 skills，不是 OpenCode 风格的 `.opencode/command` slash 文件。
- Harness hooks 通过 `.specify/extensions.yml` 自动运行。
- 如 gate 失败，先看 `.harness/state.json`、`PROJECT.md`、`SESSION_SUMMARY.md`。
- `AGENTS.md` 只定义共享项目规则；若项目导出了 `docs/roles/*.md`，角色职责从对应角色章程读取。

## Codex App

- 可以通过 slash 列表找到已启用 skills。
- 更稳的方式是直接使用 `$skill`，例如：
  - `$discovery`
  - `$spec-prep`
  - `$speckit-specify`
  - `$speckit-clarify`
  - `$plan-prep`
  - `$speckit-plan`
  - `$speckit-tasks`
  - `$autopilot`
  - `$experience-capture`
- 若你希望当前 App 会话担任 CTO，而不是直接写代码，先明确说明当前身份是 CTO，并要求读取 `docs/roles/cto.md`。
- CTO 默认应把用户给出的方向视为继续推进授权，而不是把 discovery / spec / plan / tasks 的阶段完成点当成等待确认点。
- 当 CTO 要创建 worker 时，先写 `.harness/briefs/*.md` 派工单，再运行 `./scripts/run-worker.sh <派工单文件>`。不要裸调 `codex exec`，因为标准脚本会自动注入 worker 身份。
- 若你希望吸收 Hermes 风格的方法论，建议只吸收它的计划、拆解、调试和复核思路；具体行为仍按本项目的 `docs/roles/*.md` 与 `scripts/run-*.sh` 执行。
- 当一轮调研、排障或交付形成了可复用的项目经验时，优先更新或新建 `.agents/skills/<skill-slug>/SKILL.md`；可直接使用 `$experience-capture` 帮你完成。

## Codex CLI

- 以显式 skill 名称触发为主，例如：`Use speckit-plan on the current feature.`
- 推荐阶段顺序与 App 相同：`discovery -> spec-prep -> speckit-specify -> speckit-clarify -> plan-prep -> speckit-plan -> speckit-tasks -> autopilot`。
- 若采用多角色模式，可用 `scripts/run-worker.sh <派工单文件>` 启动 worker，会话会自动读取 `docs/roles/worker.md`。
- 若你要继续同一个 worker 会话，而不是新开一个，可用 `scripts/run-worker-resume.sh <派工单文件|记录文件|记录名>`。
- 若你希望在终端中直接启动一个 CLI 版 CTO，可用 `scripts/run-cto-loop.sh <方向说明文件>`；该角色会优先写 worker 派工单，再调用 worker。
- CLI 版 CTO 也应默认持续推进到可交付结果或真实阻塞，而不是停在治理文档完成点。
- 若你要继续同一个 CTO 会话，而不是新开一个，可用 `scripts/run-cto-resume.sh <方向说明文件|记录文件|记录名>`。
- 如果本轮工作沉淀出了可反复复用的项目经验，可在当前项目里直接创建或更新 `.agents/skills/<skill-slug>/SKILL.md`，并同步 `memory-bank/lessons-learned.md`。
- `scripts/run-worker.sh` 不只是“帮你运行命令”，它还负责把该会话明确设成 worker 角色，并固定 worker 的必读文件和回传格式。
- `scripts/run-worker.sh` 与 `scripts/run-cto-loop.sh` 还会把 session id 记录到 `.harness/workers/*.json` 或 `.harness/cto/*.json`，供后续 resume 使用。
- Hermes 风格的推荐分工可以这样映射到当前脚手架：
  - Hermes `writing-plans` -> CTO 先完善 discovery / plan / tasks 或写高质量派工单
  - Hermes `subagent-driven-development` -> CTO 用 `run-worker.sh` / `run-worker-resume.sh` 驱动 worker
  - Hermes `test-driven-development` / `systematic-debugging` / `requesting-code-review` -> 作为 worker 的执行纪律与复核准则
  - 项目经验沉淀 -> 用 `experience-capture` 或 `memory-update` 把稳定经验提升为本地 skill

## 角色文件与启动脚本

- `docs/roles/cto.md`：给 App 或 CLI 中的 CTO 角色使用，负责方向、优先级、风险和验收判断。
- `docs/roles/worker.md`：给执行角色使用，负责编码、测试、调研和最小正确交付。
- `docs/roles/worker-brief-template.md`：CTO 派工时可复用的派工单模板。
- `scripts/codex-session-lib.sh`：一个共享辅助脚本；负责解析 `thread.started` 事件、写入 session 记录文件，以及供 resume 脚本读取记录。
- `scripts/run-worker.sh`：一个 `bash` 脚本；作用是把 worker 角色章程和某份派工单一起交给 `codex exec`，并记录 session id。
- `scripts/run-worker-resume.sh`：一个 `bash` 脚本；作用是读取 worker session 记录，再用 `codex exec resume` 继续同一个 worker 会话。
- `scripts/run-cto-loop.sh`：一个 `bash` 脚本；作用是把 CTO 角色章程和某份方向说明一起交给 `codex exec`，并记录 session id。
- `scripts/run-cto-resume.sh`：一个 `bash` 脚本；作用是读取 CTO session 记录，再用 `codex exec resume` 继续同一个 CTO 会话。

`.sh` 是脚本文件扩展名，表示这是一段可在终端中执行的 `bash` 脚本。这里的脚本本身不做架构决策，只负责用统一方式启动对应角色。

## Session 记录

- 新建 worker 会话后，记录文件默认写到 `.harness/workers/<派工单名>.json`。
- 新建 CTO 会话后，记录文件默认写到 `.harness/cto/<方向说明名>.json`。
- 记录文件里至少会包含：
  - `session_id`
  - `thread_id`
  - `source_file_path`
  - `latest_message_path`
  - `latest_events_path`
  - `launches`
- 续跑时优先传原始派工单 / 方向说明路径，或直接传记录文件路径。脚本会自动找到对应 session id。

## Harness 约定

- `discovery` 是 write-through：accepted discovery 必须落到 `.harness/intake/discovery.md`。
- `PROJECT.md`、`RUNBOOK.md`、`SESSION_SUMMARY.md` 的 `HARNESS` 区块由 hook 和 `python3 scripts/harness.py` 维护。
- 进入 implement 前，确保 `./scripts/validate.sh` 已是项目真实验证入口。
- `review-qa`、`session-handoff`、`memory-update` 仍可作为深度人工补充流程使用。
