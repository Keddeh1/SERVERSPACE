#!/usr/bin/env bash
set -euo pipefail
# Run in an owner-managed checkout with preconfigured Git credentials.
mode="${1:-inspect}"
remote="${2:-origin}"
branch="${3:-estate/native-operating-environment}"
git check-ref-format --branch "$branch" >/dev/null
[[ "$(git branch --show-current)" == "$branch" ]] || { echo "Wrong checkout branch" >&2; exit 2; }
[[ -z "$(git status --porcelain)" ]] || { echo "Working tree is dirty" >&2; exit 2; }
git fetch -- "$remote" "refs/heads/$branch"
local=$(git rev-parse HEAD)
upstream=$(git rev-parse FETCH_HEAD)
if [[ "$local" == "$upstream" ]]; then echo "equal $local"; exit 0; fi
if git merge-base --is-ancestor "$local" "$upstream"; then
  echo "incoming $upstream"
  [[ "$mode" != pull ]] || git merge --ff-only "$upstream"
elif git merge-base --is-ancestor "$upstream" "$local"; then
  echo "outgoing $local"
  [[ "$mode" != push ]] || git push -- "$remote" "HEAD:refs/heads/$branch"
else
  echo "Divergent history; explicit merge required" >&2
  exit 3
fi
