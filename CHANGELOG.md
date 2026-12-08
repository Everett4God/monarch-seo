# Changelog

All notable changes to Monarch SEO are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/).
Versions follow [Semantic Versioning](https://semver.org/).

---

## [1.0.2] - 2026-12-08

### Fixed

- CONNECTORS.md named a Playwright MCP package that doesn't exist
  (`@anthropic-ai/mcp-server-playwright`). It now points to Microsoft's
  `@playwright/mcp`, with the one-time setup command, since the repo doesn't
  install it automatically.
- CONNECTORS.md said Google has no official MCP for GA4. Google publishes one
  (`analytics-mcp`, read-only); the GA4 entry now describes it. Search Console
  still has community options only.
- README said 31 skills in two places; there are 33.
- CLAUDE.md, SETUP.md, references/tools/README.md and six skills called
  Playwright "bundled." It isn't installed with Monarch; they now call it the
  default browser and a one-time setup. SETUP-projects.md regenerated.

### Added

- Microsoft 365 connector entry in CONNECTORS.md.
- README sections marked for the everett4god.com Monarch pages, so edits to
  them reach the site with each release.

---

## [1.0.1] - 2026-12-08

### Fixed

- CONNECTORS.md incorrectly claimed Google has first-party MCP servers for
  Search Console and GA4. Updated to state no official Google MCP exists for
  either and point to community options.

---

## [1.0.0] - 2026-12-08

First public release.

### Skills (33)

**Content (9):** keyword-research, serp-analysis, competitor-analysis, content-brief,
title-meta-optimizer, content-gap, internal-linking, cannibalization-audit, local-seo

**Technical (8):** technical-audit, gsc-regex, schema-generator, redirect-mapper,
screaming-frog-reader, backlink-analysis, log-file-analysis, hreflang

**Reporting (4):** monthly-report, seo-news-brief, seo-report, algorithm-update

**Core (10):** bulletproof, search-status, monarch-tasks, feed-update, page-reader,
writing-style, unslopify, monarch-help, monarch, monarch-update

**Setup (2):** tool-setup, template-learn

### Highlights

- Dual install: Claude Code (clone repo) or Claude Desktop Projects (paste SETUP-projects.md)
- `bin/init-client` creates isolated client project directories
- Template learning from completed deliverables (blueprints)
- Persistent style feedback across sessions
- Evidence tier system for sourcing (4 tiers, official sources preferred)
- Bulletproof adversarial claim checking
- Unslopify deliverable cleanup
- Writing-style layer always on (anti-AI-slop rules)
- Lite mode for compact output
- Auto-compact generator keeps Projects instructions under 200K chars
- `/monarch` launcher shows all skills with example asks
- `/monarch-update` pulls latest from repo
- Monarch house style (gunmetal/teal industrial branding)
- Website: landing page, setup guide, help page at everett4god.com/monarch-seo/

[1.0.1]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.0.1
[1.0.0]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.0.0
