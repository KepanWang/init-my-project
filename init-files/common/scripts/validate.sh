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
  ".harness/state.json"
  ".harness/intake/discovery.md"
  ".harness/pending-review.md"
  "memory-bank/lessons-learned.md"
  "workflows/discovery.md"
  "workflows/spec-prep.md"
  "workflows/plan-prep.md"
  "workflows/autopilot.md"
  "docs/workflow/constitution-seed.md"
  "scripts/harness.py"
  "scripts/validate-governance.sh"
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

if [[ -x "scripts/validate-governance.sh" ]]; then
  "scripts/validate-governance.sh"
else
  printf '%s\n' "scripts/validate-governance.sh is not executable; governance validation failed." >&2
  exit 1
fi

if [[ -x "scripts/test.sh" ]]; then
  "scripts/test.sh"
else
  printf '%s\n' "scripts/test.sh is not executable; skipping project tests."
fi

printf '%s\n' "Bootstrap validation passed. Keep project-specific lint, test, and build checks inside scripts/test.sh and RUNBOOK.md."
