#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
project_root="$(cd "${script_dir}/../.." && pwd)"
cd "${project_root}"

required_files=(
  "AGENTS.md"
  ".harness/state.json"
  ".harness/intake/discovery.md"
  ".harness/intake/review-feedback.md"
  ".harness/pending-review.md"
  ".my-project/PROJECT.md"
  ".my-project/DECISIONS.md"
  ".my-project/TASKS.jsonl"
  ".my-project/SESSION_SUMMARY.md"
  ".my-project/RUNBOOK.md"
  ".my-project/path-registry.json"
  ".my-project/memory/lessons-learned.md"
  ".my-project/goals/active.md"
  ".my-project/goals/history.md"
  ".my-project/skill-tests/README.md"
  ".my-project/skill-tests/trigger-prompts.json"
  ".my-project/raw/README.md"
  ".my-project/workflows/discovery.md"
  ".my-project/workflows/goal-setting.md"
  ".my-project/workflows/skill-development.md"
  ".my-project/workflows/spec-prep.md"
  ".my-project/workflows/plan-prep.md"
  ".my-project/workflows/autopilot.md"
  ".my-project/docs/workflow/constitution-seed.md"
  ".my-project/scripts/harness.py"
  ".my-project/scripts/validate-governance.sh"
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

if [[ -x ".my-project/scripts/validate-governance.sh" ]]; then
  ".my-project/scripts/validate-governance.sh"
else
  printf '%s\n' ".my-project/scripts/validate-governance.sh is not executable; governance validation failed." >&2
  exit 1
fi

if [[ -x ".my-project/scripts/test.sh" ]]; then
  ".my-project/scripts/test.sh"
else
  printf '%s\n' ".my-project/scripts/test.sh is not executable; skipping project tests."
fi

printf '%s\n' "Bootstrap validation passed. Keep project-specific lint, test, and build checks inside .my-project/scripts/test.sh and .my-project/RUNBOOK.md."
