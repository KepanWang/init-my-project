# SESSION_SUMMARY.md

## 最后更新

- 2026-05-27

## 本次变更

- 已调研 `obra/superpowers` 的 skill 行为训练、触发测试、subagent review 和 bootstrap 思路，并将可取部分纳入本仓库框架设计。
- 已把新一代 Harness 作为 canonical 主线：`init-files/common/` 现在承载 `.harness` 与 `.my-project` 模板，`init-files/adapters/codex/` 直接承载 Codex + Speckit + subagent 协作模型。
- 已移除旧双轨命名与额外版本参数：删除独立版本 manifests/profiles/source trees，`codex` / `codex-full` 直接导出 canonical 框架。
- 已新增 goal 体系：`.my-project/goals/active.md`、`.my-project/goals/history.md`、`goal-setting` workflow / docs / Codex skill / OpenCode command。
- 已新增 skill 构建与触发测试体系：`skill-development` workflow / docs / Codex skill / OpenCode command，以及 `.my-project/skill-tests/` 测试记录模板。
- 已补强 subagent 角色层：新增 CEO、product-manager、cto、customer-manager、engineer、reviewer 等角色章程，并把 reviewer 纳入 autopilot 与 review workflow。
- 已新增轻量 `$using-harness` skill，用于会话开始或压缩后快速确认 active goal、最小 read set、Harness gate、Speckit skill 路由与 subagent 调度。
- 已更新 `README.md`、`AGENTS.md`、`PROJECT.md`、`DECISIONS.md`、`init-my-project` help、manifests、profiles、migration doc 和 audit 脚本，使导出路径统一到 `.my-project/`。
- 已完成六个 profile 的真实导出回归，并验证 bundle copy-install 与 tarball install 后的导出链路。

## 验证

- Passing: `python3 -m py_compile init-files/common/.my-project/scripts/harness.py`
- Passing: `python3 -m json.tool init-files/manifests/*.json`（逐个 manifest）
- Passing: `bash -n init-my-project scripts/audit-bootstrap-drift.sh scripts/install-bundle.sh scripts/package-bundle.sh scripts/install-from-tarball.sh`
- Passing: `./init-my-project /tmp/init-my-project-canonical-regression/{minimal,common,opencode,codex,opencode-full,codex-full} ... --local-source . --no-git-init`
- Passing: 以上导出项目均通过 governance / validate 校验；`codex-full` 与 `opencode-full` 的 `deploy-preview.sh` 保持可执行。
- Passing: `./scripts/audit-bootstrap-drift.sh` 对 codex / opencode 导出项目通过。
- Passing: bundle install 后导出 codex，并通过 `./.my-project/scripts/validate.sh`。
- Passing: tarball install 后导出 opencode，并通过 `./.my-project/scripts/validate.sh`。

## 当前状态

- 当前框架主线已从双轨切到单一 canonical Harness。
- Codex profile 现在是 CEO/orchestrator + Speckit + subagent roles 的主力模板。
- OpenCode profile 已跟随 `.my-project` 路径和 canonical Harness 脚本。

## 下一步

- 若回归通过，可再考虑补一组真实 agent 触发测试脚本，用于自动验证 project skills 是否被 prompt 吊起。

## 下次会话优先阅读文件

- `AGENTS.md`
- `PROJECT.md`
- `DECISIONS.md`
- `TASKS.jsonl`
- `SESSION_SUMMARY.md`
