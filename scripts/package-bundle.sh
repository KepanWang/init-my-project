#!/usr/bin/env bash

set -euo pipefail

usage() {
  printf '%s\n' \
    '用法：scripts/package-bundle.sh [--output FILE] [--no-compat-sh]' \
    '' \
    '构建可分发的 init-my-project bundle tar.gz。' \
    '同时会把 `install-from-tarball.sh` 复制到输出目录，便于目标机单命令安装。' \
    '' \
    '选项：' \
    '  --output FILE      输出文件，默认 `dist/init-my-project-bundle.tar.gz`' \
    '  --no-compat-sh     不打包兼容别名 `init-my-project.sh`' \
    '  -h, --help         显示帮助'
}

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
output_file="${repo_root}/dist/init-my-project-bundle.tar.gz"
installer_output=""
install_compat_sh=1

while [[ $# -gt 0 ]]; do
  case "$1" in
    --output)
      if [[ $# -lt 2 ]]; then
        printf '--output 缺少参数值\n' >&2
        exit 1
      fi
      output_file="$2"
      shift 2
      ;;
    --no-compat-sh)
      install_compat_sh=0
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      printf '未知参数：%s\n' "$1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

tmp_dir="$(mktemp -d)"
trap 'rm -rf "${tmp_dir}"' EXIT

package_root="${tmp_dir}/init-my-project-bundle"
mkdir -p "${package_root}/bin" "${package_root}/share/init-my-project"
cp "${repo_root}/init-my-project" "${package_root}/share/init-my-project/init-my-project"
cp -R "${repo_root}/init-files" "${package_root}/share/init-my-project/init-files"

cat > "${package_root}/bin/init-my-project" <<'EOF'
#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bundle_root="$(cd "${script_dir}/../share/init-my-project" && pwd)"

export INIT_MY_PROJECT_BUNDLE_ROOT="${bundle_root}"
exec "${bundle_root}/init-my-project" "$@"
EOF

chmod 0755 \
  "${package_root}/bin/init-my-project" \
  "${package_root}/share/init-my-project/init-my-project"

if [[ ${install_compat_sh} -eq 1 ]]; then
  cp "${package_root}/bin/init-my-project" "${package_root}/bin/init-my-project.sh"
  chmod 0755 "${package_root}/bin/init-my-project.sh"
fi

mkdir -p "$(dirname "${output_file}")"
tar -C "${tmp_dir}" -czf "${output_file}" "$(basename "${package_root}")"
installer_output="$(dirname "${output_file}")/install-from-tarball.sh"
cp "${repo_root}/scripts/install-from-tarball.sh" "${installer_output}"
chmod 0755 "${installer_output}"

printf '已生成 bundle 包：%s\n' "${output_file}"
printf '已复制 tarball 安装器：%s\n' "${installer_output}"
