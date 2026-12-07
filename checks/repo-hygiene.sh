#!/usr/bin/env bash
# repo-hygiene.sh — scan the monarch-seo repo for client names, agency branding,
# and personal data that should not appear in a public release.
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
  # Game IP — design is inspired-by only, no direct references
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

# --- Check for common data leaks ---

# Email addresses (not in .gitignore or this script)
EMAIL_MATCHES=$(cd "$REPO_ROOT" && echo "$FILES" | xargs grep -ilE '[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}' 2>/dev/null || true)
if [ -n "$EMAIL_MATCHES" ]; then
  echo "WARN: Possible email addresses found in:"
  echo "$EMAIL_MATCHES" | sed 's/^/  /'
  echo "  (Review these — example emails like user@example.com are fine)"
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
