# Tools & Integrations Reference

This directory documents every SEO tool the team uses, how it connects to Monarch, and
how to get data from it.

## Connection methods

Tools connect to Monarch in one of four ways, ranked from most to least automated:

### 1. MCP connector (live data)
The tool has an MCP server that Claude can call directly. Data flows in real time - no
exports, no copy-paste. This is the ideal setup.

**How to set up:**
- Claude Code (CLI, desktop app or IDE): `claude mcp add` in a terminal, then `/mcp`
  inside a session to check it and sign in. See "Adding connectors from the Claude
  Code CLI" in `CONNECTORS.md`.
- Claude Desktop: add it under Connectors (remote servers) or in the app's MCP
  server config (local servers).

The tool-setup skill walks through either.

### 2. API access (scriptable)
The tool has an API that can be called from the machine Claude is running on. Data is
pulled on demand via scripts or direct API calls.

**How to set up:** Configure API keys in environment or project settings.

### 3. Web UI with browser access
The tool has a web interface that Claude can interact with via browser tools (Claude in
Chrome or built-in browser). Data is read from the UI.

**How to set up:** Log in to the tool in the browser. Claude navigates and reads.

### 4. Manual export (user provides)
The tool requires manual export - the user pulls a CSV, PDF, or screenshot and provides
it to Monarch. This is the fallback for tools without automation.

**How to set up:** The tool's reference file documents exactly how to export, including
which report, what filters, what format, and where to click.

## Tool files

Each tool gets its own file documenting:
- What it is and what data it provides
- Connection method (which of the 4 above)
- Setup instructions for that connection method
- What data Monarch pulls from it and for which skills
- Export instructions (for method 4) with step-by-step detail

## Current tools

### Search & ranking
- `google-search-console.md` - Rankings, impressions, clicks, CTR, index coverage
- `google-analytics.md` - Traffic, conversions, user behavior
- `semrush.md` - Keyword research, position tracking, competitive analysis, backlinks
- `ahrefs.md` - Keyword research, rank tracking, backlink analysis (alternative to SEMrush)
- `dataforseo.md` - API-first SERP/keyword/backlink data (budget alternative)

### Technical & performance
- `screaming-frog.md` - Site crawls, technical audits, redirect chains (MCP in v24)
- `pagespeed-insights.md` - Core Web Vitals, Lighthouse scores, field + lab data

### Crawl & fetch
- `firecrawl.md` - Web scraping API with JS rendering, clean markdown extraction

### Browser (default)
- Playwright - Headless browser for rendering, screenshots, DOM reading. Set up once
  with Microsoft's `@playwright/mcp` (Node 20+). No separate reference file needed. See `CONNECTORS.md`.

See `CONNECTORS.md` in the repo root for the full setup guide with MCP configuration
steps for each tool.
