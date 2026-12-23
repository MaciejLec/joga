#!/usr/bin/env bash
# Commituje i wypycha zmiany po każdej edycji wykonanej przez Claude Code.
# GitHub Actions (.github/workflows/pages.yml) buduje i publikuje stronę na Pages po pushu.
set -u

cd "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel)}" || exit 0

# Brak zmian -> nic do roboty
if [ -z "$(git status --porcelain)" ]; then
  exit 0
fi

changed=$(git status --porcelain | awk '{print $2}' | head -5 | paste -sd ', ' -)
git add -A
git commit -q -m "Aktualizacja strony: ${changed}

Co-Authored-By: Claude Haiku 5.5 <noreply@anthropic.com>" || exit 0

err=$(mktemp)
if git push -q origin main 2>"$err"; then
  echo "Wypchnięto na GitHub; Pages zaktualizuje się po zakończeniu Actions." >&2
else
  echo "UWAGA: push nie powiódł się, zmiany są zacommitowane lokalnie. Szczegóły: $(cat "$err")" >&2
fi
rm -f "$err"
exit 0
