#!/usr/bin/env bash

set -euo pipefail

target_dir="${1:-.}"
target_dir="$(cd "${target_dir}" && pwd)"

legacy_files=(
  "memory-bank/projectbrief.md"
  "memory-bank/product-context.md"
  "memory-bank/active-context.md"
  "memory-bank/tech-context.md"
  "memory-bank/decision-log.md"
)

status=0

check_file() {
  local rel="$1"
  if [[ -e "${target_dir}/${rel}" ]]; then
    printf 'FOUND    %s\n' "${rel}"
    return 0
  fi
  printf 'MISSING  %s\n' "${rel}"
  status=1
  return 1
}

printf 'Audit target: %s\n' "${target_dir}"
printf '\nCore harness files\n'
check_file ".harness/state.json"
check_file ".harness/intake/discovery.md"
check_file ".harness/intake/review-feedback.md"
check_file ".harness/pending-review.md"
check_file ".my-project/scripts/harness.py"
check_file ".my-project/scripts/validate-governance.sh"

printf '\nCanonical docs\n'
check_file "AGENTS.md"
check_file ".my-project/PROJECT.md"
check_file ".my-project/DECISIONS.md"
check_file ".my-project/TASKS.jsonl"
check_file ".my-project/SESSION_SUMMARY.md"
check_file ".my-project/RUNBOOK.md"
check_file ".my-project/memory/lessons-learned.md"
check_file ".my-project/goals/active.md"

printf '\nLegacy memory files\n'
for rel in "${legacy_files[@]}"; do
  if [[ -e "${target_dir}/${rel}" ]]; then
    printf 'LEGACY   %s\n' "${rel}"
    status=1
  else
    printf 'CLEAN    %s\n' "${rel}"
  fi
done

printf '\nTooling guides\n'
opencode_doc="${target_dir}/.my-project/docs/tooling/opencode.md"
codex_doc="${target_dir}/.my-project/docs/tooling/codex.md"
if [[ -f "${opencode_doc}" && -f "${codex_doc}" ]]; then
  printf 'CONFLICT .my-project/docs/tooling exports both opencode.md and codex.md\n'
  status=1
elif [[ -f "${opencode_doc}" ]]; then
  printf 'OK       .my-project/docs/tooling/opencode.md\n'
elif [[ -f "${codex_doc}" ]]; then
  printf 'OK       .my-project/docs/tooling/codex.md\n'
else
  printf 'WARN     no profile-specific tooling guide found\n'
fi

if [[ -x "${target_dir}/.my-project/scripts/validate-governance.sh" ]]; then
  printf '\nRunning governance validator\n'
  if ! (cd "${target_dir}" && ./.my-project/scripts/validate-governance.sh); then
    status=1
  fi
fi

exit "${status}"
