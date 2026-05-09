#!/usr/bin/env bash

set -euo pipefail

usage() {
  printf '%s\n' \
    '用法：scripts/install-bundle.sh [--prefix DIR] [--no-compat-sh]' \
    '' \
    '把当前仓库复制安装到系统 prefix 中，而不是软链接到当前工作目录。' \
    '' \
    '选项：' \
    '  --prefix DIR      安装前缀，默认 `~/.local`' \
    '  --no-compat-sh    不安装兼容别名 `init-my-project.sh`' \
    '  -h, --help        显示帮助'
}

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
prefix="${HOME}/.local"
install_compat_sh=1

while [[ $# -gt 0 ]]; do
  case "$1" in
    --prefix)
      if [[ $# -lt 2 ]]; then
        printf '--prefix 缺少参数值\n' >&2
        exit 1
      fi
      prefix="$2"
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

bundle_dir="${prefix}/share/init-my-project"
bin_dir="${prefix}/bin"

mkdir -p "${tmp_dir}/bundle" "${tmp_dir}/bin"
cp "${repo_root}/init-my-project" "${tmp_dir}/bundle/init-my-project"
cp -R "${repo_root}/init-files" "${tmp_dir}/bundle/init-files"

cat > "${tmp_dir}/bin/init-my-project" <<'EOF'
#!/usr/bin/env bash

set -euo pipefail

script_dir="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bundle_root="$(cd "${script_dir}/../share/init-my-project" && pwd)"

export INIT_MY_PROJECT_BUNDLE_ROOT="${bundle_root}"
exec "${bundle_root}/init-my-project" "$@"
EOF

chmod 0755 "${tmp_dir}/bundle/init-my-project" "${tmp_dir}/bin/init-my-project"

mkdir -p "${prefix}/share" "${bin_dir}"
rm -rf "${bundle_dir}"
cp -R "${tmp_dir}/bundle" "${bundle_dir}"
rm -f "${bin_dir}/init-my-project" "${bin_dir}/init-my-project.sh"
cp "${tmp_dir}/bin/init-my-project" "${bin_dir}/init-my-project"
chmod 0755 "${bin_dir}/init-my-project"

if [[ ${install_compat_sh} -eq 1 ]]; then
  cp "${tmp_dir}/bin/init-my-project" "${bin_dir}/init-my-project.sh"
  chmod 0755 "${bin_dir}/init-my-project.sh"
fi

printf '已安装 bundle 到 %s\n' "${bundle_dir}"
printf '已安装命令到 %s\n' "${bin_dir}/init-my-project"

if [[ ${install_compat_sh} -eq 1 ]]; then
  printf '已安装兼容别名到 %s\n' "${bin_dir}/init-my-project.sh"
fi
