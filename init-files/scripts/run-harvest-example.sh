#!/usr/bin/env bash

set -euo pipefail

if [[ $# -lt 1 ]]; then
  printf 'Usage: %s /path/to/project [/path/to/project2 ...]\n' "$0" >&2
  exit 1
fi

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_root="$(cd "${script_dir}/.." && pwd)"

python3 "${script_dir}/harvest-experience.py" \
  --base-url "${LM_STUDIO_BASE_URL:-http://127.0.0.1:1234/v1}" \
  --model "${LM_STUDIO_MODEL:-local-model}" \
  --prompt-file "${project_root}/prompts/experience-harvest-system.md" \
  --output-dir "${project_root}/experience" \
  "$@"
