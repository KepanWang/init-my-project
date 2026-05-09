#!/usr/bin/env bash

set -euo pipefail

usage() {
  printf '%s\n' \
    '用法：scripts/install-from-tarball.sh [bundle.tar.gz] [--prefix DIR]' \
    '' \
    '从已生成的 bundle tar.gz 安装 init-my-project 到系统 prefix。' \
    '若未显式传入 bundle 路径，默认读取脚本同目录下的 `init-my-project-bundle.tar.gz`。' \
    '' \
    '选项：' \
    '  --prefix DIR      安装前缀，默认 `~/.local`' \
    '  -h, --help        显示帮助'
}

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
prefix="${HOME}/.local"
bundle_file="${script_dir}/init-my-project-bundle.tar.gz"
bundle_arg_consumed=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --prefix)
      if [[ $# -lt 2 ]]; then
        printf -- '--prefix 缺少参数值\n' >&2
        exit 1
      fi
      prefix="$2"
      shift 2
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      if [[ ${bundle_arg_consumed} -eq 0 ]]; then
        bundle_file="$1"
        bundle_arg_consumed=1
        shift
      else
        printf '未知参数：%s\n' "$1" >&2
        usage >&2
        exit 1
      fi
      ;;
  esac
done

if [[ ! -f "${bundle_file}" ]]; then
  printf '未找到 bundle 文件：%s\n' "${bundle_file}" >&2
  exit 1
fi

tmp_dir="$(mktemp -d)"
trap 'rm -rf "${tmp_dir}"' EXIT

tar -xzf "${bundle_file}" -C "${tmp_dir}"

package_root=""
while IFS= read -r candidate; do
  package_root="${candidate}"
  break
done < <(find "${tmp_dir}" -mindepth 1 -maxdepth 1 -type d | sort)

if [[ -z "${package_root}" ]]; then
  printf 'bundle 中未找到顶层目录：%s\n' "${bundle_file}" >&2
  exit 1
fi

if [[ ! -x "${package_root}/bin/init-my-project" ]]; then
  printf 'bundle 中缺少命令包装器：%s\n' "${package_root}/bin/init-my-project" >&2
  exit 1
fi

if [[ ! -x "${package_root}/share/init-my-project/init-my-project" ]]; then
  printf 'bundle 中缺少主脚本：%s\n' "${package_root}/share/init-my-project/init-my-project" >&2
  exit 1
fi

if [[ ! -d "${package_root}/share/init-my-project/init-files" ]]; then
  printf 'bundle 中缺少模板目录：%s\n' "${package_root}/share/init-my-project/init-files" >&2
  exit 1
fi

bin_dir="${prefix}/bin"
share_dir="${prefix}/share"
bundle_dir="${share_dir}/init-my-project"

mkdir -p "${bin_dir}" "${share_dir}"
rm -rf "${bundle_dir}"
cp -R "${package_root}/share/init-my-project" "${bundle_dir}"

find "${package_root}/bin" -mindepth 1 -maxdepth 1 -type f | while IFS= read -r source_file; do
  target_file="${bin_dir}/$(basename "${source_file}")"
  rm -f "${target_file}"
  cp "${source_file}" "${target_file}"
  chmod 0755 "${target_file}"
done

printf '已从 tarball 安装 bundle 到 %s\n' "${bundle_dir}"
printf '已安装命令目录到 %s\n' "${bin_dir}"
