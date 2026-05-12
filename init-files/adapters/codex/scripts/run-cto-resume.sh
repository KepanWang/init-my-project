#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./codex-session-lib.sh
source "${script_dir}/codex-session-lib.sh"

usage() {
  printf '%s\n' \
    '用法：scripts/run-cto-resume.sh <方向说明文件|记录文件|记录名> [续跑说明文件] [项目目录]' \
    '' \
    '继续一个已经创建过的 CTO 会话。脚本会从记录文件读取 session id，' \
    '再调用 `codex exec resume` 把同一个 CTO 会话接着跑下去。' \
    '' \
    '参数：' \
    '  <方向说明文件|记录文件|记录名>  原始方向说明、记录文件，或记录名' \
    '  [续跑说明文件]                  可选；补充本轮续跑要求' \
    '  [项目目录]                      项目根目录；默认当前目录' \
    '' \
    '记录文件位置：' \
    '  - CTO 默认写到 `.harness/cto/<方向说明名>.json`' \
    '' \
    '说明：' \
    '  - 若你给的是方向说明路径，脚本会自动找到对应的 session 记录。' \
    '  - 若找不到记录文件，说明这个 CTO 会话还没有被 `scripts/run-cto-loop.sh` 创建过。'
}

if [[ $# -lt 1 || $# -gt 3 ]]; then
  usage >&2
  exit 1
fi

if [[ "${1}" == "-h" || "${1}" == "--help" ]]; then
  usage
  exit 0
fi

reference_input="$1"
continuation_input=""
project_input="."

if [[ $# -eq 2 ]]; then
  if [[ -d "${2}" ]]; then
    project_input="$2"
  else
    continuation_input="$2"
  fi
elif [[ $# -eq 3 ]]; then
  continuation_input="$2"
  project_input="$3"
fi

ensure_codex

project_dir="$(resolve_dir "${project_input}")"
record_path="$(resolve_record_from_reference "${project_dir}" "cto" "${reference_input}")"

if [[ ! -f "${record_path}" ]]; then
  printf '未找到 CTO session 记录：%s\n' "${record_path}" >&2
  exit 1
fi

thread_id="$(session_record_field "${record_path}" "thread_id")"
direction_path="$(session_record_field "${record_path}" "source_file_path")"
role_path="$(session_record_field "${record_path}" "role_path")"
record_name="$(session_record_field "${record_path}" "name")"
previous_message_path="$(session_record_field "${record_path}" "latest_message_path")"
started_at="$(utc_timestamp)"
safe_started_at="$(safe_timestamp)"
named_output_path="${project_dir}/.harness/runs/${record_name}-last.md"
generic_output_path="${project_dir}/.harness/runs/cto-last.md"
events_path="${project_dir}/.harness/runs/${record_name}-resume-${safe_started_at}.jsonl"

ensure_project_local_file "${project_dir}" "${direction_path}" "方向说明"
ensure_project_local_file "${project_dir}" "${role_path}" "CTO 角色章程"

continuation_path=""
if [[ -n "${continuation_input}" ]]; then
  continuation_path="$(resolve_file "${continuation_input}")"
  ensure_project_local_file "${project_dir}" "${continuation_path}" "续跑说明文件"
fi

mkdir -p "$(dirname "${named_output_path}")"

prompt="$(cat <<EOF
你是在继续这个项目中的 CTO 会话。

继续前按顺序重新读取以下文件：
1. \`AGENTS.md\`
2. \`docs/roles/cto.md\`
3. \`${direction_path}\`
4. \`${previous_message_path}\`
EOF
)"

if [[ -n "${continuation_path}" ]]; then
  prompt="${prompt}
5. \`${continuation_path}\`"
fi

prompt="${prompt}

严格遵守 CTO 角色章程：
- 延续当前 thread 的上下文，不要把这次续跑当成新 CTO 会话。
- 把当前方向说明视为继续推进的授权，除非明确碰到 stop condition，不要在 discovery / spec / plan / tasks 的阶段边界主动停下来等确认。
- 你的目标是尽可能推进到可交付的 MVP，或至少推进到下一个最关键执行产物，而不是停在治理文档完成点。
- 多步骤或高风险任务优先先拆成足够小的计划或派工单，再进入执行。
- 优先做方向判断、派工和验收，而不是自己承担大部分实现工作。
- 需要执行时，先写 worker 派工单，再调用 \`scripts/run-worker.sh\` 或 \`scripts/run-worker-resume.sh\`。
- 默认优先一个任务一个 fresh worker；只有同一任务继续推进时才优先 resume 旧 worker。
- 当你做出稳定决策时，保持共享项目事实为最新。
- 当本轮形成了项目内可复用的经验、避坑或命令序列时，更新 \`memory-bank/lessons-learned.md\`，并创建或更新 \`.agents/skills/<skill-slug>/SKILL.md\`。

结束时请用以下中文小标题汇报：
- 决策
- 下一步 worker 动作
- 成功检查
- 阻塞项
"

printf '继续 CTO：项目=%s 记录=%s session_id=%s\n' "${project_dir}" "${record_path}" "${thread_id}"

(
  cd "${project_dir}"
  codex exec resume \
    --skip-git-repo-check \
    --full-auto \
    --json \
    -o "${named_output_path}" \
    "${thread_id}" \
    "${prompt}" \
    > "${events_path}" < /dev/null
)

cp "${named_output_path}" "${generic_output_path}"

thread_id_from_run="$(thread_id_from_events "${events_path}")"
update_session_record \
  "${record_path}" \
  "cto" \
  "${record_name}" \
  "${thread_id_from_run}" \
  "${project_dir}" \
  "${role_path}" \
  "cto_direction" \
  "${direction_path}" \
  "${named_output_path}" \
  "${events_path}" \
  "resume" \
  "${started_at}"

printf 'CTO session 已续跑：%s\n' "${thread_id_from_run}"
printf 'CTO 记录文件已更新：%s\n' "${record_path}"
printf 'CTO 最后一条消息已写入：%s\n' "${named_output_path}"
