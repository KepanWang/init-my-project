#!/usr/bin/env bash

set -euo pipefail

if [[ -f "package.json" ]] && command -v npm >/dev/null 2>&1; then
  npm test
elif [[ -f "pyproject.toml" ]] && command -v pytest >/dev/null 2>&1; then
  pytest
elif [[ -f "go.mod" ]] && command -v go >/dev/null 2>&1; then
  go test ./...
else
  printf '%s\n' "No known test runner detected. Add the project-specific test command to .my-project/scripts/test.sh after /discovery confirms the stack."
fi
