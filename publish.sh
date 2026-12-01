#!/usr/bin/env bash
# publish.sh —— 一键发布：重建清单 → 提交 → 推送 → 等 Pages 部署
#
# 用法：
#   ./publish.sh                 # 提交信息自动用时间
#   ./publish.sh "加一篇向量库评测"
#
# 前提：本目录已 git init 并关联了 GitHub 远端（见 README 的「首次发布」）。

set -euo pipefail
cd "$(dirname "$0")"

# 1. 重建清单，顺便查漏（有文件没登记 / 登记了文件不存在）
echo "▶ 重建清单…"
python3 build_manifest.py --scan

# 2. 提交
if ! git rev-parse --git-dir >/dev/null 2>&1; then
  echo "✗ 当前目录还不是 git 仓库，先执行首次发布（见 README）："
  echo "  git init -b main && git add -A && git commit -m init"
  echo "  git remote add origin https://github.com/<用户名>/<仓库名>.git"
  echo "  git push -u origin main"
  exit 1
fi

git add -A
if git diff --cached --quiet; then
  echo "✓ 没有改动，跳过提交"
else
  msg="${1:-更新站点 $(date '+%Y-%m-%d %H:%M')}"
  git commit -q -m "$msg"
  echo "✓ 已提交：$msg"
fi

# 3. 推送（Pages 会在 push 后自动重新构建，不用再去 Settings 点）
if ! git remote get-url origin >/dev/null 2>&1; then
  echo "✗ 还没配置远端。先执行："
  echo "  git remote add origin https://github.com/<用户名>/<仓库名>.git"
  exit 1
fi

echo "▶ 推送…"
git push -q origin HEAD
echo "✓ 已推送"

# 4. 打印站点地址（仓库名带 .github.io 时是用户主页，路径不同）
url=$(git remote get-url origin)
user=$(echo "$url" | sed -E 's#.*github\.com[:/]([^/]+)/([^/]+?)(\.git)?$#\1#')
repo=$(echo "$url" | sed -E 's#.*github\.com[:/]([^/]+)/([^/]+?)(\.git)?$#\2#')
if [ "$repo" = "$user.github.io" ]; then
  echo "▶ 站点：https://$user.github.io/"
else
  echo "▶ 站点：https://$user.github.io/$repo/"
fi
echo "  （构建通常 30～60 秒，稍等刷新）"
