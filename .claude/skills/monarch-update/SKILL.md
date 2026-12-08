---
name: monarch-update
description: Pull the latest Monarch skills and improvements from the repo.
---

# Monarch Update

Pull the latest version of Monarch from GitHub.

## Process

1. Run `git pull` in the monarch-seo repo directory
2. Report what changed:
   - If there were updates: list the commit messages since the last version
   - If already up to date: say so
3. Show the current version from the **Version** line in CLAUDE.md
4. If SETUP-projects.md was updated, remind the user to re-paste it into their Claude Desktop project if they use Projects

## Rules
- Run `git pull` immediately - don't explain what you're about to do
- If the pull fails (network, merge conflict, etc.), say what went wrong and how to fix it
- Keep the output short - commit subjects only, not full messages
