#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_root="$(cd "${script_dir}/../.." && pwd)"
cd "${project_root}"

if ! command -v python3 >/dev/null 2>&1; then
  printf '%s\n' "python3 is required for governance validation." >&2
  exit 1
fi

python3 ".my-project/scripts/harness.py" validate-governance
