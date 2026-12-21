# Changelog

All notable changes to Monarch SEO are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/).
Versions follow [Semantic Versioning](https://semver.org/).

---

## [Unreleased]

## [1.3.2] - 2026-12-21

### Fixed

- `monarch` now works when it's run through a symlink, such as `~/.local/bin/monarch`. Before, it looked for clients and skills in the wrong folder.

## [1.3.1] - 2026-12-09

### Added

- What's new after an update: the first `monarch` start on a new version prints up to six items from that version's CHANGELOG.md section, once. A fresh install, a missing section or the update-check off switch shows nothing.

## [1.3.0] - 2026-12-09

### Added

- Update check on startup: `monarch` and `monarch.cmd` print one line when a newer release tag is on GitHub (3 second timeout, at most every 6 hours, silent offline). Turn it off with `MONARCH_NO_UPDATE_CHECK=1` or a `.no-update-check` file.
- `monarch --update` pulls the latest release (fast-forward only, stops on local changes).
- `bin/monarch.cmd`: Windows launcher for PowerShell and Command Prompt with the
  same commands as `bin/monarch`. `monarch --new` creates the client through Git
  Bash. README shows the one-line PowerShell PATH setup.
- `.gitattributes`: keeps `bin/` scripts and Python files LF on Windows
  checkouts so Git Bash can run them, and `.cmd` files CRLF.
- Startup banner: plain `monarch` now opens with the Monarch eye in ASCII, with
  the version, skill count and client count beside it. Both launchers draw it in
  Monarch teal on color terminals and in plain text when `NO_COLOR` is set.
- Delivery check (CLAUDE.md): every deliverable now gets a Bulletproof triage, an
  Unslopify pass, a script check and a check block at the end before it's shown.
  "Bulletproof this" still runs the full gauntlet. "Skip checks" leaves them off.
- `checks/deliverable-check.py`: flags banned words and phrases from the writing
  rules, em dashes, sources with no date, numbers with no source and a missing
  Data sources line. Standard library only.
- Data check (CLAUDE.md and 22 data skills): each data skill checks what's
  connected (MCP, API, browser, export) before it starts, says what it's working
  from, and names the source of every number.
- `references/writing-rules.md`: the writing rules, loaded every session through
  an import in CLAUDE.md, so they apply whether or not the writing-style skill runs.
- Template usage log: each delivery saves its draft to `data/drafts/` and an entry
  to `blueprints/usage-log.md`. "Here's what we sent" records the final version.
  "Improve this template" proposes changes only from patterns in two or more entries.
- `init-client --upgrade`: brings older client folders up to the current layout.
  The launchers run it when they open a client.
- Repo hygiene check now blocks each client's own names (folder name, company and
  website from `client-info.md`) plus anything in the git-ignored
  `checks/blocked-names.local.txt`.

### Changed

- Skills moved from category folders to `.claude/skills/<skill-name>/SKILL.md`,
  the layout Claude Code documents, so all 34 load as skills. The categories stay
  in the README for reading.
- Client CLAUDE.md files import `style-feedback.md`, so corrections load at the
  start of every session. The writing-style skill now saves corrections to that
  file itself in Claude Code.
- Monthly report, SEO report and algorithm update briefing run the delivery check
  instead of offering quality checks at the end.
- `build/generate-projects-setup.py` inlines included files, adds the data and
  delivery checks to the Projects file, and no longer repeats the core SEO concepts.

## [1.2.0] - 2026-12-08

### Added

- Helper scripts that move heavy data work out of the conversation (Phase 1 of
  docs/token-reduction-plan.md). Each saves the complete data to a file and
  hands Claude a short JSON summary with exact values and any source limits:
  - page-reader: `fetch-page.py` (source vs. rendered page extraction),
    `psi-fetch.py` (PageSpeed Insights), `crux-fetch.py` (Chrome UX Report),
    `wayback-fetch.py` (Wayback Machine capture history).
  - screaming-frog-reader: `parse-sf-export.py` (crawl issue detection across
    merged CSV tabs).
  - monthly-report: `gsc-export-parser.py` (Search Console Performance
    exports) and `ga4-export-parser.py` (GA4 report exports).
- docs/helper-scripts.md: setup, usage and output format.
- README: "Helper script setup" with Playwright install and a step-by-step
  Google API key (PageSpeed Insights API and Chrome UX Report API) saved as
  `MONARCH_GOOGLE_KEY`.
- requirements.txt (Playwright only, for rendering in fetch-page.py).

### Changed

- page-reader, screaming-frog-reader, monthly-report, technical-audit,
  schema-generator, unslopify, feed-update, serp-analysis, content-gap and
  cannibalization-audit now call the helper scripts when the session can run
  them, and fall back to the old method when it can't.
- README Python prerequisite mentions the helper scripts.
- .gitignore ignores `script-output/`.
- token-reduction-plan.md marks Phase 1 built, records the decisions, and
  fixes the PageSpeed Insights endpoint.

---

## [1.1.1] - 2026-12-08

### Added

- CONNECTORS.md: "Adding connectors from the Claude Code CLI" section with
  `claude mcp add`, `claude mcp list`, `/mcp`, scopes, and what a policy block
  looks like.
- README: Windows notes for Claude Code (PowerShell install, adding
  `%USERPROFILE%\.local\bin` to the user PATH when the Environment Variables
  window is blocked, Git for Windows for `bin/init-client`, `python` vs `python3`).

### Changed

- Connector setup steps in CONNECTORS.md, references/tools/ and the tool-setup
  skill no longer assume Claude Desktop. Each gives the Claude Code command
  first and the Claude Desktop route second, using each vendor's official MCP
  where one exists (Semrush, Ahrefs, GA4, DataForSEO, Firecrawl, Screaming Frog).
- template-learn and writing-style now say where blueprints and
  style-feedback.md live in Claude Code (the client folder) as well as in
  Claude Desktop (project knowledge).
- monarch-schedule now runs client tasks on this computer (Claude Code
  desktop app, "Only on this computer") by default. Cloud tasks from
  `/schedule` work from a fresh clone, so they can't see the gitignored
  `clients/` folder, local MCP servers or local files; the skill now says so
  and keeps the cloud for work that needs no client data. The auto-update
  template runs locally.
- README: launcher setup covers macOS (`~/.zshrc`) and says to clone into your
  home folder; Windows notes cover running `monarch` from Git Bash and opening a
  client from PowerShell.
- README Python prerequisite now names what uses Python (the Projects generator
  and Python-based MCP servers such as the GA4 MCP).
- SETUP-projects.md regenerated.

### Fixed

- README skills table said "all 33" and left out monarch-schedule. CLAUDE.md
  and the `/monarch` menu now list monarch-schedule too.

---

## [1.1.0] - 2026-12-08

Client projects now live inside the Monarch repo tree, so every client
inherits all skills, the root CLAUDE.md, and shared learnings automatically.
No more isolated directories with missing config. CLI is the recommended
install path.

### Added

- **Client projects inside the repo.** `bin/init-client` creates clients
  under `monarch-seo/clients/`. Skills, persona, and core instructions
  cascade down automatically. No symlinks, no path config, no duplication.
- **`monarch` launcher.** `monarch acme-corp` opens Claude Code in the
  right client directory. `monarch --new <name>` creates and opens.
  `monarch` lists all clients. Add `monarch-seo/bin` to your PATH once
  and daily usage is one command.
- **monarch-schedule skill (#34).** Set up recurring SEO tasks: monthly
  reports, weekly rank checks, content audits, competitor monitoring,
  auto-updates, and news briefs. Six pre-built templates plus custom tasks.
  Uses Claude Code scheduled tasks.
- **Prerequisites section in README.** Git, Python 3.10+, and Claude Code
  listed up front. Windows users warned away from the Microsoft Store
  Python (use python.org or winget instead).
- **Version tracking.** CLAUDE.md carries the version number, CHANGELOG.md
  documents every release, `monarch-update` shows the version after pulling,
  and GitHub Releases are tagged.

### Changed

- `bin/init-client` no longer accepts a parent directory argument. Clients
  are always created under `clients/`.
- `clients/` is gitignored -- client data stays local, never hits the
  public repo.
- README quick start rewritten around the `monarch` launcher.
- Skill count: 33 -> 34 (updated in README, docs, and generator).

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

[1.3.2]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.3.2
[1.3.1]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.3.1
[1.3.0]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.3.0
[1.2.0]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.2.0
[1.1.1]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.1.1
[1.1.0]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.1.0
[1.0.2]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.0.2
[1.0.1]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.0.1
[1.0.0]: https://github.com/Everett4God/monarch-seo/releases/tag/v1.0.0
