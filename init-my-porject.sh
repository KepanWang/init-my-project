#!/usr/bin/env bash

set -euo pipefail

usage() {
  cat <<'EOF'
Usage: ./init-my-porject.sh [--force] [target-directory]

Exports files from init-files/ into the target directory.

Options:
  --force    overwrite existing files in the target directory
  -h, --help show this help message

If target-directory is omitted, the current working directory is used.
EOF
}

force=0
target_dir="${PWD}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --force)
      force=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      target_dir="$1"
      shift
      ;;
  esac
done

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source_dir="${script_dir}/init-files"

if [[ ! -d "${source_dir}" ]]; then
  printf 'Source directory not found: %s\n' "${source_dir}" >&2
  exit 1
fi

mkdir -p "${target_dir}"

copied=0
skipped=0

while IFS= read -r source_file; do
  filename="$(basename "${source_file}")"
  target_file="${target_dir}/${filename}"

  if [[ -e "${target_file}" && ${force} -ne 1 ]]; then
    printf 'skip %s (already exists)\n' "${filename}"
    skipped=$((skipped + 1))
    continue
  fi

  cp "${source_file}" "${target_file}"
  printf 'copy %s\n' "${filename}"
  copied=$((copied + 1))
done < <(find "${source_dir}" -maxdepth 1 -type f | sort)

printf 'done: copied=%d skipped=%d target=%s\n' "${copied}" "${skipped}" "${target_dir}"
