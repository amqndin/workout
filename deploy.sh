#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"

if [ "$(git branch --show-current)" != "main" ]; then
  echo "Switch to main first."
  exit 1
fi

BASE="$(mktemp -d /tmp/opencode/workout-ghpages.XXXXXX)"
WT="$BASE/deploy"

cleanup() {
  git worktree remove --force "$WT" >/dev/null 2>&1 || true
  rmdir "$BASE" 2>/dev/null || true
}
trap cleanup EXIT

echo "==> Building English"
node ./quartz/bootstrap-cli.mjs build -d content -C quartz.config.yaml -o public

echo "==> Building Russian"
node ./quartz/bootstrap-cli.mjs build -d content-ru -C quartz.config.ru.yaml -o public/ru

echo "==> Committing and pushing main"
git add -A
if git diff --cached --quiet; then
  echo "No source changes to commit."
else
  git commit -m "Update workout vault"
  git push origin main
fi

echo "==> Fetching gh-pages"
git fetch origin gh-pages

echo "==> Deploying to gh-pages"
git worktree add --detach "$WT" origin/gh-pages
rsync -a --delete --exclude=.git public/ "$WT/"
git -C "$WT" add -A

if git -C "$WT" diff --cached --quiet; then
  echo "No site changes to deploy."
else
  git -C "$WT" commit -m "Deploy to GitHub Pages"
  git -C "$WT" push origin HEAD:gh-pages
fi

echo "==> Done"
