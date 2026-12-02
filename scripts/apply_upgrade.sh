#!/usr/bin/env bash
set -euo pipefail
BUNDLE_ROOT="${1:-$(cd "$(dirname "$0")/.." && pwd)}"
REPO_ROOT="$(pwd)"
CURRENT="$(git branch --show-current)"
[[ "$CURRENT" == "main" ]] || { echo "Expected branch main; found $CURRENT" >&2; exit 1; }
[[ -z "$(git status --porcelain)" ]] || { echo "Working tree is dirty; stop." >&2; exit 1; }
REMOTE="$(git remote get-url origin)"
[[ "$REMOTE" =~ github.com[:/]lshariprasad/CCU_VLSI_Preparation(\.git)?$ ]] || {
  echo "Unexpected origin: $REMOTE" >&2; exit 1;
}
BRANCH="portfolio-polish-2"
if git show-ref --verify --quiet "refs/heads/$BRANCH"; then
  echo "Local branch $BRANCH already exists; inspect it manually." >&2; exit 1
fi
git switch -c "$BRANCH"
MANIFEST="$BUNDLE_ROOT/upgrade-files.txt"
[[ -f "$MANIFEST" ]] || { echo "Missing bundle manifest $MANIFEST" >&2; exit 1; }
while IFS= read -r REL; do
  [[ -z "$REL" || "$REL" == \#* ]] && continue
  [[ -f "$BUNDLE_ROOT/$REL" ]] || { echo "Missing bundle file $REL" >&2; exit 1; }
  mkdir -p "$REPO_ROOT/$(dirname "$REL")"
  cp -f "$BUNDLE_ROOT/$REL" "$REPO_ROOT/$REL"
done < "$MANIFEST"
git add --pathspec-from-file="$MANIFEST"
git commit -m "docs: apply research portfolio documentation"
echo "No push was performed."
echo "Review changes and tests, then run: git push -u origin $BRANCH"
