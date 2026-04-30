#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_root="$(cd "${script_dir}/.." && pwd)"
cd "${project_root}"

required_files=(
  "AGENTS.md"
  "PROJECT.md"
  "DECISIONS.md"
  "TASKS.jsonl"
  "SESSION_SUMMARY.md"
  "RUNBOOK.md"
  "workflows/discovery.md"
  "workflows/spec-prep.md"
  "workflows/plan-prep.md"
  "workflows/autopilot.md"
  "docs/workflow/constitution-seed.md"
)

missing=0
for file in "${required_files[@]}"; do
  if [[ ! -f "${file}" ]]; then
    printf 'missing required bootstrap file: %s\n' "${file}" >&2
    missing=1
  fi
done

if [[ ${missing} -ne 0 ]]; then
  exit 1
fi

if [[ -x "scripts/test.sh" ]]; then
  "scripts/test.sh"
else
  printf '%s\n' "scripts/test.sh is not executable; skipping project tests."
fi

printf '%s\n' "Bootstrap validation passed. Add project-specific lint, test, and build checks here when commands are confirmed."
