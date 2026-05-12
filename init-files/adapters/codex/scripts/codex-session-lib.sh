#!/usr/bin/env bash

resolve_dir() {
  cd "$1" && pwd
}

resolve_file() {
  local file_path="$1"
  local file_dir
  file_dir="$(cd "$(dirname "${file_path}")" && pwd)"
  printf '%s/%s\n' "${file_dir}" "$(basename "${file_path}")"
}

ensure_codex() {
  if ! command -v codex >/dev/null 2>&1; then
    printf '%s\n' '未找到 codex CLI，请先安装并登录。' >&2
    exit 1
  fi
}

ensure_project_local_file() {
  local project_dir="$1"
  local file_path="$2"
  local label="$3"

  if [[ ! -f "${file_path}" ]]; then
    printf '%s不存在：%s\n' "${label}" "${file_path}" >&2
    exit 1
  fi

  case "${file_path}" in
    "${project_dir}"/*) ;;
    *)
      printf '%s\n' "${label}必须放在项目目录内，便于 codex exec 读取。" >&2
      exit 1
      ;;
  esac
}

strip_extension() {
  local base_name
  base_name="$(basename "$1")"
  printf '%s\n' "${base_name%.*}"
}

utc_timestamp() {
  python3 - <<'PY'
from datetime import datetime, timezone
print(datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"))
PY
}

safe_timestamp() {
  python3 - <<'PY'
from datetime import datetime, timezone
print(datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ"))
PY
}

record_dir_for_role() {
  local project_dir="$1"
  local role="$2"

  case "${role}" in
    worker)
      printf '%s/.harness/workers\n' "${project_dir}"
      ;;
    cto)
      printf '%s/.harness/cto\n' "${project_dir}"
      ;;
    *)
      printf '未知角色：%s\n' "${role}" >&2
      exit 1
      ;;
  esac
}

default_record_path() {
  local project_dir="$1"
  local role="$2"
  local source_file="$3"
  local record_name
  record_name="$(strip_extension "${source_file}")"
  printf '%s/%s.json\n' "$(record_dir_for_role "${project_dir}" "${role}")" "${record_name}"
}

thread_id_from_events() {
  local events_path="$1"
  python3 - "${events_path}" <<'PY'
import json
import sys

events_path = sys.argv[1]
thread_id = ""

with open(events_path, "r", encoding="utf-8") as handle:
    for raw_line in handle:
        raw_line = raw_line.strip()
        if not raw_line:
            continue
        try:
            event = json.loads(raw_line)
        except json.JSONDecodeError:
            continue
        if event.get("type") == "thread.started":
            thread_id = event.get("thread_id", "")
            break

if not thread_id:
    raise SystemExit("未能从 JSON 事件中解析出 thread_id")

print(thread_id)
PY
}

session_record_field() {
  local record_path="$1"
  local field_name="$2"
  python3 - "${record_path}" "${field_name}" <<'PY'
import json
import sys

record_path, field_name = sys.argv[1:]
with open(record_path, "r", encoding="utf-8") as handle:
    payload = json.load(handle)

value = payload
for part in field_name.split("."):
    if not isinstance(value, dict) or part not in value:
        raise SystemExit(f"记录文件中缺少字段：{field_name}")
    value = value[part]

if isinstance(value, (dict, list)):
    print(json.dumps(value, ensure_ascii=False))
else:
    print(value)
PY
}

update_session_record() {
  local record_path="$1"
  local role="$2"
  local record_name="$3"
  local thread_id="$4"
  local project_dir="$5"
  local role_path="$6"
  local source_kind="$7"
  local source_file_path="$8"
  local latest_message_path="$9"
  local latest_events_path="${10}"
  local run_mode="${11}"
  local updated_at="${12}"

  python3 - "${record_path}" "${role}" "${record_name}" "${thread_id}" "${project_dir}" "${role_path}" "${source_kind}" "${source_file_path}" "${latest_message_path}" "${latest_events_path}" "${run_mode}" "${updated_at}" <<'PY'
import json
import os
import sys

(
    record_path,
    role,
    record_name,
    thread_id,
    project_dir,
    role_path,
    source_kind,
    source_file_path,
    latest_message_path,
    latest_events_path,
    run_mode,
    updated_at,
) = sys.argv[1:]

record = {}
if os.path.exists(record_path):
    with open(record_path, "r", encoding="utf-8") as handle:
        record = json.load(handle)

created_at = record.get("created_at", updated_at)
launches = record.get("launches", [])
launches.append(
    {
        "mode": run_mode,
        "session_id": thread_id,
        "thread_id": thread_id,
        "started_at": updated_at,
        "events_path": latest_events_path,
        "last_message_path": latest_message_path,
    }
)

record.update(
    {
        "role": role,
        "name": record_name,
        "session_id": thread_id,
        "thread_id": thread_id,
        "project_dir": project_dir,
        "role_path": role_path,
        "source_file_kind": source_kind,
        "source_file_path": source_file_path,
        "latest_message_path": latest_message_path,
        "latest_events_path": latest_events_path,
        "last_mode": run_mode,
        "created_at": created_at,
        "updated_at": updated_at,
        "launches": launches,
    }
)

os.makedirs(os.path.dirname(record_path), exist_ok=True)
with open(record_path, "w", encoding="utf-8") as handle:
    json.dump(record, handle, ensure_ascii=False, indent=2)
    handle.write("\n")
PY
}

resolve_record_from_reference() {
  local project_dir="$1"
  local role="$2"
  local reference="$3"
  local explicit_path=""
  local record_dir
  local candidate_name

  record_dir="$(record_dir_for_role "${project_dir}" "${role}")"

  if [[ -f "${reference}" ]]; then
    explicit_path="$(resolve_file "${reference}")"
    case "${explicit_path}" in
      *.json)
        printf '%s\n' "${explicit_path}"
        return 0
        ;;
      *)
        printf '%s\n' "$(default_record_path "${project_dir}" "${role}" "${explicit_path}")"
        return 0
        ;;
    esac
  fi

  candidate_name="${reference}"
  if [[ -f "${record_dir}/${candidate_name}.json" ]]; then
    printf '%s/%s.json\n' "${record_dir}" "${candidate_name}"
    return 0
  fi

  printf '%s\n' "${record_dir}/${candidate_name}.json"
}
