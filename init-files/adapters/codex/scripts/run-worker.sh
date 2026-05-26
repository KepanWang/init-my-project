#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# shellcheck source=./codex-session-lib.sh
source "${script_dir}/codex-session-lib.sh"

usage() {
  printf '%s\n' \
    '用法：scripts/run-worker.sh <派工单文件> [项目目录]' \
    '' \
    '启动一个 Codex CLI worker 会话。脚本会让 worker 自动读取：' \
    '  - AGENTS.md' \
    '  - docs/roles/worker.md' \
    '  - 指定的 worker 派工单' \
    '' \
    '参数：' \
    '  <派工单文件>   项目内的 worker 派工单文件，例如 .harness/briefs/worker-login.md' \
    '  [项目目录]     项目根目录；默认当前目录' \
    '' \
    '说明：' \
    '  - 这是一个 bash 脚本，用来标准化启动 codex exec。' \
    '  - 它会把 session id 记录到 `.harness/workers/<派工单名>.json`，供后续 resume 使用。'
}

if [[ $# -lt 1 || $# -gt 2 ]]; then
  usage >&2
  exit 1
fi

if [[ "${1}" == "-h" || "${1}" == "--help" ]]; then
  usage
  exit 0
fi

brief_input="$1"
project_input="${2:-.}"

ensure_codex

project_dir="$(resolve_dir "${project_input}")"
brief_path="$(resolve_file "${brief_input}")"
role_path="${project_dir}/docs/roles/worker.md"
record_name="$(strip_extension "${brief_path}")"
record_path="$(default_record_path "${project_dir}" "worker" "${brief_path}")"
started_at="$(utc_timestamp)"
safe_started_at="$(safe_timestamp)"
named_output_path="${project_dir}/.harness/runs/${record_name}-last.md"
generic_output_path="${project_dir}/.harness/runs/worker-last.md"
events_path="${project_dir}/.harness/runs/${record_name}-create-${safe_started_at}.jsonl"

ensure_project_local_file "${project_dir}" "${brief_path}" "worker 派工单"
ensure_project_local_file "${project_dir}" "${role_path}" "worker 角色章程"

mkdir -p "$(dirname "${named_output_path}")"

prompt="$(cat <<EOF
你是这个项目中的 worker 执行角色。

开始前按顺序读取以下文件：
1. \`AGENTS.md\`
2. \`docs/roles/worker.md\`
3. \`${brief_path}\`

严格遵守 worker 角色章程：
- 只在派发给你的派工单范围内行动。
- 不要接管 CTO 的职责，例如重新排优先级或擅自扩 scope。
- 若任务涉及行为变化、bugfix 或重构，默认采用 TDD 思路，除非派工单明确说明不适用。
- 若遇到失败或异常，先做根因调查，再修复，不要连续堆叠猜测性改动。
- 完成相关验证。
- 当派工单或项目工作流要求时，更新持久事实文件。
- 若本轮形成了可复用的项目经验、避坑或命令序列，可额外追加 \`经验候选\` 小标题，供 CTO 决定是否沉淀为项目内 skill。

结束时请用以下中文小标题汇报：
- 已变更
- 已验证
- 阻塞项
- 需要决策
EOF
)"

printf '启动 worker：项目=%s 派工单=%s\n' "${project_dir}" "${brief_path}"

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
  "worker" \
  "${record_name}" \
  "${thread_id}" \
  "${project_dir}" \
  "${role_path}" \
  "worker_brief" \
  "${brief_path}" \
  "${named_output_path}" \
  "${events_path}" \
  "create" \
  "${started_at}"

printf 'worker session_id：%s\n' "${thread_id}"
printf 'worker 记录文件已写入：%s\n' "${record_path}"
printf 'worker 最后一条消息已写入：%s\n' "${named_output_path}"
