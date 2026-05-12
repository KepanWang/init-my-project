#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./codex-session-lib.sh
source "${script_dir}/codex-session-lib.sh"

usage() {
  printf '%s\n' \
    '用法：scripts/run-worker-resume.sh <派工单文件|记录文件|记录名> [续跑说明文件] [项目目录]' \
    '' \
    '继续一个已经创建过的 worker 会话。脚本会从记录文件读取 session id，' \
    '再调用 `codex exec resume` 把同一个 worker 会话接着跑下去。' \
    '' \
    '参数：' \
    '  <派工单文件|记录文件|记录名>  原始派工单、记录文件，或记录名' \
    '  [续跑说明文件]                  可选；补充本轮续跑要求' \
    '  [项目目录]                      项目根目录；默认当前目录' \
    '' \
    '记录文件位置：' \
    '  - worker 默认写到 `.harness/workers/<派工单名>.json`' \
    '' \
    '说明：' \
    '  - 若你给的是派工单路径，脚本会自动找到对应的 session 记录。' \
    '  - 若找不到记录文件，说明这个 worker 还没有被 `scripts/run-worker.sh` 创建过。'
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
record_path="$(resolve_record_from_reference "${project_dir}" "worker" "${reference_input}")"

if [[ ! -f "${record_path}" ]]; then
  printf '未找到 worker session 记录：%s\n' "${record_path}" >&2
  exit 1
fi

thread_id="$(session_record_field "${record_path}" "thread_id")"
brief_path="$(session_record_field "${record_path}" "source_file_path")"
role_path="$(session_record_field "${record_path}" "role_path")"
record_name="$(session_record_field "${record_path}" "name")"
previous_message_path="$(session_record_field "${record_path}" "latest_message_path")"
started_at="$(utc_timestamp)"
safe_started_at="$(safe_timestamp)"
named_output_path="${project_dir}/.harness/runs/${record_name}-last.md"
generic_output_path="${project_dir}/.harness/runs/worker-last.md"
events_path="${project_dir}/.harness/runs/${record_name}-resume-${safe_started_at}.jsonl"

ensure_project_local_file "${project_dir}" "${brief_path}" "worker 派工单"
ensure_project_local_file "${project_dir}" "${role_path}" "worker 角色章程"

continuation_path=""
if [[ -n "${continuation_input}" ]]; then
  continuation_path="$(resolve_file "${continuation_input}")"
  ensure_project_local_file "${project_dir}" "${continuation_path}" "续跑说明文件"
fi

mkdir -p "$(dirname "${named_output_path}")"

prompt="$(cat <<EOF
你是在继续这个项目中的 worker 会话。

继续前按顺序重新读取以下文件：
1. \`AGENTS.md\`
2. \`docs/roles/worker.md\`
3. \`${brief_path}\`
4. \`${previous_message_path}\`
EOF
)"

if [[ -n "${continuation_path}" ]]; then
  prompt="${prompt}
5. \`${continuation_path}\`"
fi

prompt="${prompt}

严格遵守 worker 角色章程：
- 延续当前 thread 的上下文，不要把这次续跑当成新 worker。
- 继续在派工单范围内推进下一个最小正确动作。
- 若上次已有阻塞项，优先处理阻塞项，或明确说明仍被阻塞。
- 若任务涉及行为变化、bugfix 或重构，默认沿用 TDD 思路继续推进，除非派工单明确说明不适用。
- 若遇到失败或异常，先做根因调查，再修复，不要连续堆叠猜测性改动。
- 完成相关验证。
- 当派工单或项目工作流要求时，更新持久事实文件。
- 若本轮形成了可复用的项目经验、避坑或命令序列，可额外追加 \`经验候选\` 小标题，供 CTO 决定是否沉淀为项目内 skill。

结束时请用以下中文小标题汇报：
- 已变更
- 已验证
- 阻塞项
- 需要决策
"

printf '继续 worker：项目=%s 记录=%s session_id=%s\n' "${project_dir}" "${record_path}" "${thread_id}"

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
  "worker" \
  "${record_name}" \
  "${thread_id_from_run}" \
  "${project_dir}" \
  "${role_path}" \
  "worker_brief" \
  "${brief_path}" \
  "${named_output_path}" \
  "${events_path}" \
  "resume" \
  "${started_at}"

printf 'worker session 已续跑：%s\n' "${thread_id_from_run}"
printf 'worker 记录文件已更新：%s\n' "${record_path}"
printf 'worker 最后一条消息已写入：%s\n' "${named_output_path}"
