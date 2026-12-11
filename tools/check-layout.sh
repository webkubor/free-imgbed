#!/usr/bin/env bash
# 目录分类门禁（add.sh / imgbed push / CI 共用）；分类规则见 docs/guide/structure.md
# 用法：tools/check-layout.sh [--dest <目录>]
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

ICON_KINDS='social|ai|bank'
ASSET_DIRS='icons|projects|blog|person|temp'
# 非素材目录与根文件：文档站、工具、品牌登记、评审页、相册应用快照
OTHER_DIRS='docs|tools|brand|design|web|\.github'
ROOT_FILES='\.gitattributes|\.gitignore|AGENTS\.md|BRAND-ASSETS\.md|INDEX\.md|LICENSE|README\.md|TEMPLATES\.md|llms\.txt'
EXTS='avif|png|jpg|jpeg|webp|gif|svg|bmp|mp4|mov|webm'
NAME='[A-Za-z0-9][A-Za-z0-9._-]*'

HINT="落点应为 icons/{${ICON_KINDS//|/,}}/、projects/<项目>/、blog/、person/ 或 temp/YYYY-MM/（见 docs/guide/structure.md）"

# 校验一个目录落点（不含文件名）；返回非 0 表示不合法
valid_dir() {
  local d=${1%/}
  # 目录名不能长得像文件（防 moshu-app.png/appicon.png 式误建）
  if echo "$d" | grep -qiE "\.($EXTS)(/|$)"; then return 1; fi
  echo "$d" | grep -qE "^icons/($ICON_KINDS)(/$NAME)*$" && return 0
  echo "$d" | grep -qE "^projects/$NAME(/$NAME)*$" && return 0
  echo "$d" | grep -qE "^temp/[0-9]{4}-[0-9]{2}$" && return 0
  echo "$d" | grep -qE "^(blog|person)(/$NAME)*$" && return 0
  return 1
}

if [ "${1:-}" = "--dest" ]; then
  [ -n "${2:-}" ] || { echo "✗ --dest 需要目录参数" >&2; exit 2; }
  valid_dir "$2" || { echo "✗ 落点 $2 不合法：$HINT" >&2; exit 1; }
  exit 0
fi

fail=0
while IFS= read -r f; do
  top=${f%%/*}
  if [ "$top" = "$f" ]; then
    echo "$f" | grep -qE "^($ROOT_FILES)$" || { echo "✗ 根目录不放文件：$f"; fail=1; }
    continue
  fi
  echo "$top" | grep -qE "^($OTHER_DIRS)$" && continue
  if ! echo "$top" | grep -qE "^($ASSET_DIRS)$"; then
    echo "✗ 未分类的顶层目录：$f —— $HINT"; fail=1; continue
  fi
  dir=${f%/*}
  case "$dir" in icons|projects) echo "✗ 素材不能直接放在 $dir/ 下：$f"; fail=1; continue ;; esac
  valid_dir "$dir" || { echo "✗ 落点不合法：$f —— $HINT"; fail=1; }
done < <(git ls-files)

[ "$fail" -eq 0 ] && echo "  目录分类合规"
exit "$fail"
