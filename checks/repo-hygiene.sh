#!/usr/bin/env bash
# repo-hygiene.sh - scan the monarch-seo repo for client names, agency branding,
# and personal data that should not appear in a public release.
#
# Client names come from your own clients/ folder (each client's folder name
# and the Company and Website lines in its client-info.md) and from
# checks/blocked-names.local.txt. Both stay on your machine: git ignores them.
#
# Run before every push: ./checks/repo-hygiene.sh
# Exit 0 = clean, exit 1 = issues found.

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
FAIL=0

# --- Patterns that must not appear in repo files ---
# Add client names, agency names, and personal identifiers here.
# Case-insensitive grep.

BLOCKED_PATTERNS=(
  # Agency / parent company branding
  "merkle"
  "dentsu"
  "cardinal Path"
  # Game IP - design is inspired-by only, no direct references
  "titanfall"
  "respawn"
  "respawn entertainment"
  "electronic arts"
  # Personal identifiers (add as needed)
  # "firstname lastname"
)

# Files to scan (everything tracked by git, excluding this script itself)
FILES=$(cd "$REPO_ROOT" && git ls-files | grep -v 'checks/repo-hygiene.sh')

echo "=== Monarch SEO Repo Hygiene Check ==="
echo "Scanning $(echo "$FILES" | wc -l | tr -d ' ') tracked files..."
echo ""

for pattern in "${BLOCKED_PATTERNS[@]}"; do
  MATCHES=$(cd "$REPO_ROOT" && echo "$FILES" | xargs grep -il "$pattern" 2>/dev/null || true)
  if [ -n "$MATCHES" ]; then
    echo "FAIL: Found '$pattern' in:"
    echo "$MATCHES" | sed 's/^/  /'
    echo ""
    FAIL=1
  fi
done

# --- Client names from your own clients/ folder ---
# Each client folder (local only: git ignores clients/) adds its own names to
# the scan: the folder name, the same with spaces, and the Company and Website
# lines in its client-info.md. checks/blocked-names.local.txt (also ignored by
# git) adds any other names, one per line: people, products, internal terms.
# Names shorter than 4 characters are skipped to keep the noise down.

CLIENT_NAMES=""
add_name() {
  local n
  n="$(printf '%s' "$1" | sed -E 's#^[[:space:]]+##; s#[[:space:]]+$##; s#^https?://##; s#^www\.##; s#/.*$##')"
  if [ "${#n}" -ge 4 ]; then
    CLIENT_NAMES="$CLIENT_NAMES$n"$'\n'
  fi
  return 0
}

CLIENT_COUNT=0
if [ -d "$REPO_ROOT/clients" ]; then
  for d in "$REPO_ROOT"/clients/*/; do
    [ -d "$d" ] || continue
    CLIENT_COUNT=$((CLIENT_COUNT + 1))
    slug="$(basename "$d")"
    add_name "$slug"
    add_name "${slug//-/ }"
    if [ -f "$d/client-info.md" ]; then
      while IFS= read -r v; do
        add_name "$v"
      done < <(sed -n -E 's/^[-*][[:space:]]*\*\*(Company|Website):\*\*[[:space:]]*(.+)$/\2/p' "$d/client-info.md")
    fi
  done
fi
if [ -f "$REPO_ROOT/checks/blocked-names.local.txt" ]; then
  while IFS= read -r v || [ -n "$v" ]; do
    case "$v" in
      ''|\#*) continue ;;
    esac
    add_name "$v"
  done < "$REPO_ROOT/checks/blocked-names.local.txt"
fi

if [ -n "$CLIENT_NAMES" ]; then
  NAME_TOTAL=$(printf '%s' "$CLIENT_NAMES" | sort -u | grep -c . || true)
  echo "Scanning for $NAME_TOTAL client and local names ($CLIENT_COUNT client folders)."
  NAME_HITS=""
  while IFS= read -r n; do
    if [ -z "$n" ]; then
      continue
    fi
    m=$(cd "$REPO_ROOT" && echo "$FILES" | xargs grep -ilF -- "$n" 2>/dev/null || true)
    if [ -n "$m" ]; then
      NAME_HITS="$NAME_HITS  '$n' in: $(echo $m)"$'\n'
    fi
  done < <(printf '%s' "$CLIENT_NAMES" | sort -u)
  if [ -n "$NAME_HITS" ]; then
    echo "FAIL: Client or local names found in tracked files:"
    printf '%s' "$NAME_HITS"
    echo ""
    FAIL=1
  fi
else
  echo "No client folders or checks/blocked-names.local.txt found, so no client names to scan for."
  echo "  Add names to checks/blocked-names.local.txt to scan for them."
fi
echo ""

# --- Check for common data leaks ---

# Email addresses (not in .gitignore or this script)
EMAIL_MATCHES=$(cd "$REPO_ROOT" && echo "$FILES" | xargs grep -ilE '[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}' 2>/dev/null || true)
if [ -n "$EMAIL_MATCHES" ]; then
  echo "WARN: Possible email addresses found in:"
  echo "$EMAIL_MATCHES" | sed 's/^/  /'
  echo "  (Review these - example emails like user@example.com are fine)"
  echo ""
fi

# API keys / tokens (common patterns)
SECRET_MATCHES=$(cd "$REPO_ROOT" && echo "$FILES" | xargs grep -ilE '(api[_-]?key|api[_-]?secret|access[_-]?token|bearer |sk-[a-zA-Z0-9]{20,}|AIza[a-zA-Z0-9_-]{35})' 2>/dev/null || true)
if [ -n "$SECRET_MATCHES" ]; then
  echo "FAIL: Possible API keys or tokens found in:"
  echo "$SECRET_MATCHES" | sed 's/^/  /'
  echo ""
  FAIL=1
fi

# Client-specific blueprint files that shouldn't be committed
BLUEPRINT_MATCHES=$(cd "$REPO_ROOT" && echo "$FILES" | grep -E 'blueprint-.*-.*\.md' || true)
if [ -n "$BLUEPRINT_MATCHES" ]; then
  echo "FAIL: Client-specific blueprint files should not be committed:"
  echo "$BLUEPRINT_MATCHES" | sed 's/^/  /'
  echo ""
  FAIL=1
fi

# Style feedback file
FEEDBACK_MATCH=$(cd "$REPO_ROOT" && echo "$FILES" | grep 'style-feedback.md' || true)
if [ -n "$FEEDBACK_MATCH" ]; then
  echo "FAIL: style-feedback.md should not be committed (client-specific):"
  echo "  $FEEDBACK_MATCH"
  echo ""
  FAIL=1
fi

echo "---"
if [ $FAIL -eq 0 ]; then
  echo "PASS: No blocked patterns, secrets, or client data found."
  exit 0
else
  echo "ISSUES FOUND: Fix the items above before pushing."
  exit 1
fi
