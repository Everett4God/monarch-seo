# Connectors & MCP Setup

Monarch works best with live data connectors. This file lists every recommended
connector, what it does, which skills use it, and how to set it up.

When starting a new project, check which connectors are available and recommend
setting up any that are missing. The tool-setup skill walks through this
interactively - say "set up tools" to start.

## Default browser (set up once)

### Playwright
- **What it does:** Headless browser for rendering pages, crawling, taking
  screenshots, and reading rendered DOM. This is Monarch's default browser tool
  for on-page audits and rendered-page checks.
- **Used by:** page-reader, technical-audit, serp-analysis, content-brief,
  schema-generator (live audits), title-meta-optimizer, cannibalization-audit
- **Setup:** Add it once per machine. Needs Node.js 20 or newer.
  - Claude Code: `claude mcp add playwright npx @playwright/mcp@latest`
  - Claude Desktop: add an `mcpServers` entry named `playwright` with
    `"command": "npx"` and `"args": ["@playwright/mcp@latest"]`
- **MCP:** `@playwright/mcp` - Microsoft's official Playwright MCP server
  (github.com/microsoft/playwright-mcp).
- **Notes:** Runs headless Chromium by default. Can render JavaScript, capture
  screenshots, read full DOM. Preferred over manual browser navigation for
  batch work.

## Recommended - documents & email

### Microsoft 365
- **What it does:** Lets Claude search and read files and messages across
  SharePoint, OneDrive, Outlook, and Teams. Read-only by default. Write tools
  (email, calendar, files, Teams messages) work only if an admin turns them on.
- **Useful for:** handing template-learn a completed deliverable that lives in
  SharePoint or OneDrive, and finding client briefs, decks, and email threads
  without downloading them first.
- **Priority:** High for teams that work in Microsoft 365.
- **Setup:** Anthropic's official Claude connector, not an MCP you install.
  - Team and Enterprise plans: an Owner enables it in Organization settings →
    Connectors, and a Microsoft Entra Global Administrator approves it for the
    tenant.
  - Each user: Customize → Connectors → Microsoft 365 → Connect, then sign in
    with the work account.
  - Claude Code: claude.ai connectors show up automatically in `/mcp` when
    Claude Code is signed in with a claude.ai account (not an API key).
- **Docs:** https://support.claude.com/en/articles/12542951-set-up-the-microsoft-365-connector

## Recommended - search & ranking data

### Google Search Console
- **What it does:** Rankings, impressions, clicks, CTR, index coverage, Core Web
  Vitals, manual actions, sitemaps, links, rich result performance.
- **Used by:** monthly-report, template-learn, gsc-regex, technical-audit,
  serp-analysis, content-gap, cannibalization-audit
- **Priority:** High - most skills need GSC data.
- **MCP options:** No official Google MCP server exists for Search Console.
  Community options: search for "Google Search Console MCP" in the Claude
  Desktop MCP marketplace or on GitHub.
- **API alternative:** Google Search Console API via OAuth 2.0 service account.
  Requires a Google Cloud project with the Search Console API enabled.
- **Manual export:** Performance → Export (CSV or Google Sheets). Coverage →
  Export. See `references/tools/google-search-console.md` for detailed steps.

### Google Analytics 4
- **What it does:** Traffic, sessions, users, conversions, engagement, channel
  attribution, landing page performance, audience data.
- **Used by:** monthly-report, template-learn, content-gap, serp-analysis
- **Priority:** High - traffic data is foundational for reporting.
- **MCP options:** Google publishes an official, read-only Google Analytics MCP
  server: `analytics-mcp` on PyPI (source: github.com/googleanalytics/google-analytics-mcp).
  It needs Python 3.10+ with pipx or uv, a Google Cloud project with the Google
  Analytics Admin API and Data API enabled, Viewer access to the GA4 property, and
  Application Default Credentials with the `analytics.readonly` scope. Setup guide:
  https://developers.google.com/analytics/devguides/MCP
- **API alternative:** GA4 Data API via service account. Requires a Google Cloud
  project with the Analytics Data API enabled.
- **Manual export:** Reports → Export (CSV, PDF, or Google Sheets). Explorations
  can also be exported. See `references/tools/google-analytics.md` for steps.

### SEMrush
- **What it does:** Keyword research, position tracking, competitive analysis,
  backlink audit, site audit, traffic estimates for any domain.
- **Used by:** content-brief, content-gap, serp-analysis, monthly-report,
  cannibalization-audit, internal-linking
- **Priority:** High - primary source for keyword and competitive data.
- **MCP options:** Check Claude Desktop MCP marketplace for SEMrush connectors.
- **API alternative:** SEMrush API (paid plans only, usage-based billing). Key
  endpoints: Domain Analytics, Keyword Analytics, Backlinks.
- **Manual export:** Any report in SEMrush → Export button (CSV, XLSX, PDF).
  See `references/tools/semrush.md` for steps.

### Ahrefs (alternative to SEMrush)
- **What it does:** Keyword research, rank tracking, backlink analysis, content
  explorer, site audit, competitive analysis.
- **Used by:** Same skills as SEMrush - content-brief, content-gap, serp-analysis,
  monthly-report, cannibalization-audit, internal-linking
- **Priority:** Medium - alternative to SEMrush. Use whichever the team subscribes to.
- **MCP options:** Check Claude Desktop MCP marketplace for Ahrefs connectors.
- **API alternative:** Ahrefs API v3 (available on higher-tier plans).
- **Manual export:** Any report → Export (CSV). Site Explorer, Keywords Explorer,
  Content Explorer all support export.
- **Notes:** If both SEMrush and Ahrefs are available, use whichever the client's
  account is on. Don't mix data sources for the same metric within a single report.

### DataForSEO (budget alternative)
- **What it does:** SERP data, keyword data, backlinks, on-page analysis, rankings,
  Google Trends data, keyword clustering. API-first - no web UI.
- **Used by:** serp-analysis, content-brief, content-gap, monthly-report
- **Priority:** Medium - cheaper alternative to SEMrush/Ahrefs for API-driven
  workflows. Good for high-volume keyword data pulls.
- **MCP options:** Check Claude Desktop MCP marketplace. Community MCP servers
  may exist.
- **API:** REST API with pay-per-task pricing. Significantly cheaper than SEMrush
  or Ahrefs for bulk data pulls. Key endpoints: SERP, Keywords Data, Backlinks,
  On-Page.
- **Notes:** API-only tool. No manual export - all data comes via API calls.
  Best suited for teams comfortable with API configuration.

## Recommended - technical & performance

### Screaming Frog SEO Spider
- **What it does:** Site crawls, technical audits, redirect chain detection,
  duplicate content identification, structured data validation, JS rendering
  comparison, custom extraction.
- **Used by:** technical-audit, redirect-mapper, cannibalization-audit,
  schema-generator, internal-linking
- **Priority:** High for technical work.
- **MCP:** Screaming Frog shipped an official MCP in SEO Spider v24 with ~29
  tools, supporting streamable HTTP and STDIO modes. Enable it in SEO Spider's
  settings.
  - Community alternative: `screaming-frog-mcp` on PyPI (bzsasson/screaming-frog-mcp
    on GitHub - 99 stars, actively maintained as of late 2026). MIT licensed,
    headless and CLI-based.
  - **Status note:** The official MCP is new (v24). If you hit issues, the
    community MCP is a solid fallback.
- **CLI:** Screaming Frog supports headless CLI mode for automated crawls and
  exports. Requires a paid license and the GUI to be closed.
  `screamingfrogseospider --crawl https://example.com --export-tabs "Internal:All,Response Codes:All" --output-folder /path/to/output`
- **Manual export:** See `references/tools/screaming-frog.md` for detailed
  export steps per tab and filter.

### PageSpeed Insights / Lighthouse
- **What it does:** Core Web Vitals (LCP, INP, CLS), performance scoring,
  accessibility scoring, SEO audit checks, field data (CrUX) and lab data.
- **Used by:** technical-audit, monthly-report (CWV section), page-reader
  (performance indicators)
- **Priority:** Medium - CWV data is important for technical audits and
  reporting.
- **MCP options:** Check Claude Desktop MCP marketplace for PageSpeed or
  Lighthouse connectors.
- **API:** PageSpeed Insights API (free, no auth required for basic use; API key
  recommended for higher rate limits). Returns both field data (Chrome UX Report)
  and lab data (Lighthouse).
  `https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&strategy={mobile|desktop}`
- **Manual:** Run at pagespeed.web.dev - results can be shared via URL.
- **Notes:** Field data (real users) is more important than lab data (simulated)
  for reporting. Always prefer field data when available. Lab data is useful for
  diagnosing specific issues.

### Firecrawl (alternate fetch/crawl tool)
- **What it does:** Web scraping and crawling API. Fetches pages with JS
  rendering, extracts clean markdown or structured data, handles pagination and
  dynamic content.
- **Used by:** page-reader (as an alternative fetch method), search-status
  (fetching primary sources), feed-update (fetching articles)
- **Priority:** Low - Playwright covers most crawl needs. Firecrawl is useful as
  a backup when Playwright can't access a page, or for bulk content extraction.
- **MCP:** `firecrawl-mcp` - available via npm. Check Claude Desktop MCP
  marketplace.
- **API:** REST API with free and paid tiers.
- **Notes:** Firecrawl returns clean markdown by default, which is easier for
  Monarch to process than raw HTML. Good for content extraction. Not a
  replacement for Playwright for visual rendering - use Playwright for
  screenshots and visual audits, Firecrawl for content extraction at scale.

## Connector check behavior

Every skill that uses external data should, at the start of a task:

1. **Check which connectors are available** - look for the relevant MCP tools
   in the current session.
2. **Use the best available method** - MCP → API → Playwright/browser → manual
   export, in that order.
3. **If a key connector is missing, recommend it** - point the user to this file
   for setup instructions. Don't block the task - fall back to the next method.
4. **State the data source** - always name where the data came from so the user
   knows the pipeline.

### Connector status check
When a skill needs data, it checks for the connector in this order:
```
1. Is the MCP tool available in this session? → Use it
2. Is an API key configured? → Call the API
3. Is Playwright available? → Fetch/render the page
4. None of the above → Ask the user for a manual export, with exact steps
```

If a critical connector is missing for the task at hand, say:
> "[Connector] isn't connected yet. This skill works best with live [data type]
> data. See CONNECTORS.md for setup options, or I can work with a manual export
> if you have one."

## Setup walkthrough
Say "set up tools" or "monarch tool setup" to run the interactive setup. It
checks every connector listed here, reports what's connected and what's missing,
and walks through setup for anything the user wants to add.
