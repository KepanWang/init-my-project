#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./codex-session-lib.sh
source "${script_dir}/codex-session-lib.sh"

usage() {
  printf '%s\n' \
    '用法：scripts/run-cto-loop.sh <方向说明文件> [项目目录]' \
    '' \
    '启动一个 Codex CLI CTO 会话。脚本会让 CTO 自动读取：' \
    '  - AGENTS.md' \
    '  - docs/roles/cto.md' \
    '  - 指定的方向说明' \
    '' \
    '参数：' \
    '  <方向说明文件>    项目内的方向说明，例如 .harness/briefs/cto-direction.md' \
    '  [项目目录]        项目根目录；默认当前目录' \
    '' \
    '说明：' \
    '  - 这是一个 bash 脚本，用来标准化启动 codex exec。' \
    '  - 它会把 session id 记录到 `.harness/cto/<方向说明名>.json`，供后续 resume 使用。'
}

if [[ $# -lt 1 || $# -gt 2 ]]; then
  usage >&2
  exit 1
fi

if [[ "${1}" == "-h" || "${1}" == "--help" ]]; then
  usage
  exit 0
fi

direction_input="$1"
project_input="${2:-.}"

ensure_codex

project_dir="$(resolve_dir "${project_input}")"
direction_path="$(resolve_file "${direction_input}")"
role_path="${project_dir}/docs/roles/cto.md"
record_name="$(strip_extension "${direction_path}")"
record_path="$(default_record_path "${project_dir}" "cto" "${direction_path}")"
started_at="$(utc_timestamp)"
safe_started_at="$(safe_timestamp)"
named_output_path="${project_dir}/.harness/runs/${record_name}-last.md"
generic_output_path="${project_dir}/.harness/runs/cto-last.md"
events_path="${project_dir}/.harness/runs/${record_name}-create-${safe_started_at}.jsonl"

ensure_project_local_file "${project_dir}" "${direction_path}" "方向说明"
ensure_project_local_file "${project_dir}" "${role_path}" "CTO 角色章程"

mkdir -p "$(dirname "${named_output_path}")"

prompt="$(cat <<EOF
你是这个项目中的 CTO 角色。

开始前按顺序读取以下文件：
1. \`AGENTS.md\`
2. \`docs/roles/cto.md\`
3. \`${direction_path}\`

严格遵守 CTO 角色章程：
- 把当前方向说明视为继续推进的授权，除非明确碰到 stop condition，不要在 discovery / spec / plan / tasks 的阶段边界主动停下来等确认。
- 你的目标是尽可能推进到可交付的 MVP，或至少推进到下一个最关键执行产物，而不是停在治理文档完成点。
- 多步骤或高风险任务优先先拆成足够小的计划或派工单，再进入执行。
- 优先把实现、测试和细节调研派发给 worker。
- 需要执行时，先在项目内写 worker 派工单，再调用 \`scripts/run-worker.sh\` 或 \`scripts/run-worker-resume.sh\`。
- 不要直接手写裸 \`codex exec\` 去创建 worker；标准脚本会自动注入 worker 身份、必读文件、回传格式和 session 记录。
- 默认优先一个任务一个 fresh worker；只有同一任务继续推进时才优先 resume 旧 worker。
- 当你做出稳定决策时，保持共享项目事实为最新。
- 当本轮形成了项目内可复用的经验、避坑或命令序列时，更新 \`memory-bank/lessons-learned.md\`，并创建或更新 \`.agents/skills/<skill-slug>/SKILL.md\`。

结束时请用以下中文小标题汇报：
- 决策
- 下一步 worker 动作
- 成功检查
- 阻塞项
EOF
)"

printf '启动 CTO：项目=%s 方向说明=%s\n' "${project_dir}" "${direction_path}"

codex exec \
  -C "${project_dir}" \
  --skip-git-repo-check \
  --full-auto \
  --json \
  -o "${named_output_path}" \
  "${prompt}" \
  > "${events_path}" < /dev/null

cp "${named_output_path}" "${generic_output_path}"

thread_id="$(thread_id_from_events "${events_path}")"
update_session_record \
  "${record_path}" \
  "cto" \
  "${record_name}" \
  "${thread_id}" \
  "${project_dir}" \
  "${role_path}" \
  "cto_direction" \
  "${direction_path}" \
  "${named_output_path}" \
  "${events_path}" \
  "create" \
  "${started_at}"

printf 'CTO session_id：%s\n' "${thread_id}"
printf 'CTO 记录文件已写入：%s\n' "${record_path}"
printf 'CTO 最后一条消息已写入：%s\n' "${named_output_path}"
