# Token Reduction Plan

**Status:** Draft — planning only, no build yet
**Date:** 2026-12-07

Cut Claude token consumption by moving heavy data work (page fetching, HTML
parsing, CSV processing, API calls) into Python scripts that run locally and
hand Claude compact JSON summaries instead of raw data.

---

## Phase 1: Bundled scripts inside skills

Each script lives next to its skill in `.claude/skills/<skill>/`. Claude
calls the script, gets back a small JSON summary, and works from that.

### Scripts to build

| Script | Skill(s) it serves | What it does | Estimated token savings |
|---|---|---|---|
| `fetch-page.py` | `page-reader`, `unslopify`, `technical:schema-generator` | Playwright fetch → strips to: title, meta tags, headings tree, visible text (truncated), schema markup, canonical, robots directives, render-time, JS-dependent content flag. Returns ~2-4 KB JSON instead of ~50-200 KB raw HTML. | 90-95% per page |
| `parse-sf-export.py` | `technical:screaming-frog-reader` | Reads Screaming Frog CSV export → detects tab type from headers, runs issue detection (the logic currently described in the skill), returns prioritized issue summary as JSON. | 80-90% (a 10K-row crawl CSV can be 5+ MB) |
| `gsc-export-parser.py` | `reporting:monthly-report`, `content:serp-analysis`, `content:content-gap`, `content:cannibalization-audit` | Reads GSC CSV/TSV export → computes summary stats (top queries, position buckets, CTR by position band, movers), returns JSON. | 70-85% depending on row count |
| `ga4-export-parser.py` | `reporting:monthly-report` | Reads GA4 CSV export → computes session/user/conversion summaries, MoM/YoY deltas, returns JSON. | 70-80% |
| `psi-fetch.py` | `page-reader`, `reporting:monthly-report` | Calls PageSpeed Insights API → returns Core Web Vitals (LCP, INP, CLS), performance score, top opportunities as JSON. No HTML involved. | 95%+ (API returns ~50 KB JSON; script returns ~500 B) |
| `crux-fetch.py` | `reporting:monthly-report` | Calls CrUX API → returns field CWV data (p75 values, good/needs-improvement/poor distribution) as JSON. | 95%+ |
| `wayback-fetch.py` | `page-reader`, `feed-update` | Calls Wayback Machine API → returns snapshot list, latest snapshot URL, diff summary between two dates. | Moderate (avoids fetching archived HTML) |

### How it works

1. Skill's SKILL.md says: "Run `python3 -I .claude/skills/<skill>/fetch-page.py <url>` and work from the JSON output."
2. Script prints JSON to stdout. Claude reads the JSON.
3. If the script fails (missing dependency, network error), Claude falls back to the current behavior (ask for pasted data or use Playwright directly).
4. Scripts have no Claude-specific dependencies. They use: `playwright`, `requests`, `csv`, `json`, `sys` — standard or pip-installable.

### Shared utilities

A `scripts/lib/` directory at repo root holds shared code:

- `scripts/lib/html_summary.py` — HTML → structured summary (BeautifulSoup-based)
- `scripts/lib/csv_summary.py` — CSV → stats + top-N rows
- `scripts/lib/api_helpers.py` — Retry logic, timeout handling, JSON response trimming

Skills import from here: `from scripts.lib.html_summary import summarize`.

### Dependencies

Add a `requirements.txt` at repo root:
```
playwright>=1.40
beautifulsoup4>=4.12
requests>=2.31
lxml>=5.0
```

Playwright also needs `playwright install chromium` after pip install.

---

## Free data sources to integrate

### PageSpeed Insights API v5

- **Endpoint:** `https://www.googleapis.com/pagespeedonline/v5/runPagespeedtest`
- **Free quota:** 25,000 queries/day, 400 per 100 seconds (per Google Cloud project). *Verify: the official get-started page did not state the quota inline as of 2026-12-07; check the Cloud Console quotas page.*
- **API key:** Required (free Google Cloud API key).
- **Returns:** Lighthouse performance score, Core Web Vitals (LCP, INP, CLS), lab data, field data (from CrUX), optimization opportunities.
- **Limits:** One URL per call. Mobile or desktop, not both — two calls per URL for both. Lab data only if no CrUX field data exists.
- **Script:** `psi-fetch.py` — takes URL + strategy (mobile/desktop), returns trimmed JSON.

### Chrome UX Report (CrUX) API

- **Endpoint:** `https://chromeuxreport.googleapis.com/v1/records:queryRecord`
- **Free quota:** 150 queries/minute per Google Cloud project, no daily cap stated. *Confirmed from official docs 2026-12-07.*
- **API key:** Required (same Google Cloud key as PSI).
- **Returns:** Real-user Core Web Vitals (p75 LCP, INP, CLS), good/needs-improvement/poor percentages, by origin or specific URL, by form factor.
- **Limits:** Data is 28-day rolling average. Only available for origins/URLs with enough traffic. No historical time-series (use CrUX BigQuery dataset for that — free tier of BigQuery covers small queries).
- **Script:** `crux-fetch.py` — takes origin or URL, returns trimmed JSON.

### Google Search Console API

- **Endpoint:** `https://www.googleapis.com/webmasters/v3/`
- **Free quota:** ~1,200 queries/day per project. *Verify current limits in Cloud Console.*
- **Auth:** OAuth 2.0 (not just an API key — requires consent flow). The GSC MCP connector handles this; the script would need a service account or saved refresh token.
- **Returns:** Search analytics (queries, pages, clicks, impressions, position, CTR), sitemaps, URL inspection.
- **Limits:** 25,000 rows per query max. 16 months of data. Sampling on high-volume properties.
- **Script:** Deferred to Phase 2 — OAuth complexity makes this better suited to a service or MCP connector. For now, the export fallback (CSV paste) is the path.

### Wayback Machine Availability API

- **Endpoint:** `https://archive.org/wayback/available?url=<url>`
- **Free quota:** No key required. Rate-limited but no published quota. *Could not verify current docs (404 on help page, archive.org blocked from fetch). Assume ~15 req/min based on community reports.*
- **Auth:** None.
- **Returns:** Whether a snapshot exists, closest snapshot URL and timestamp.
- **Limits:** Availability check only — getting the actual archived page requires a second fetch to `web.archive.org/web/<timestamp>/<url>`. No bulk API.
- **Script:** `wayback-fetch.py` — takes URL + optional date range, returns snapshot list as JSON.

### Summary table

| Source | Key required | Free quota | Auth complexity | Phase |
|---|---|---|---|---|
| PageSpeed Insights | Yes (API key) | ~25K/day | Low (key only) | 1 |
| CrUX API | Yes (API key) | 150/min | Low (key only) | 1 |
| Wayback Machine | No | ~15/min (unconfirmed) | None | 1 |
| Search Console API | Yes (OAuth) | ~1.2K/day | High (OAuth flow) | 2 |

---

## Phase 2: Self-hosted Monarch service (later, personal use)

An optional FastAPI container that wraps the same scripts from Phase 1, running
on a Docker Swarm node. Returns trimmed JSON over HTTP instead of Claude calling
scripts locally.

### Architecture

```
Claude Desktop / CLI
        │
        ▼
  Monarch Service (FastAPI)
  ├── /render   — Playwright page fetch → JSON summary
  ├── /psi      — PageSpeed Insights → trimmed JSON
  ├── /crux     — CrUX API → trimmed JSON
  ├── /wayback  — Wayback availability → JSON
  ├── /parse-sf — Upload SF CSV → issue summary JSON
  └── /parse-gsc — Upload GSC CSV → stats JSON
        │
        ▼
  Same Python scripts from Phase 1
```

### Deployment

- Single Docker image, `python:3.12-slim` base + Playwright + Chromium.
- Runs as a Swarm service with 1 replica.
- API key stored as a Docker secret for the Google APIs.
- Exposed on the Tailnet only (no public endpoint).

### Integration

The service would register as an MCP server in Claude Desktop, so skills
call it the same way they call any other connector.

### Policy flag

> **Work client data should not be routed through a personal server without
> checking employer policy.** The self-hosted service is for personal sites
> and side projects. For work clients, use the bundled scripts (Phase 1)
> or the team's own tool stack. If employer policy allows it, great — but
> verify first.

---

## Build order

1. **`scripts/lib/` shared utilities** — HTML summarizer, CSV summarizer, API helpers
2. **`fetch-page.py`** — biggest token saver, used by multiple skills
3. **`psi-fetch.py` + `crux-fetch.py`** — free APIs, low complexity
4. **`parse-sf-export.py`** — high token savings on crawl data
5. **`gsc-export-parser.py` + `ga4-export-parser.py`** — export parsers
6. **`wayback-fetch.py`** — nice-to-have
7. **Update SKILL.md files** to call scripts and fall back gracefully
8. **Phase 2 service** — after Phase 1 scripts are stable and tested

---

## Open questions

- [ ] Confirm PSI API free quota (25K/day) in Cloud Console
- [ ] Confirm Wayback Machine rate limits from current docs
- [ ] Decide: should scripts live in `scripts/` at repo root or inside each skill's directory?
- [ ] Decide: `requirements.txt` at root, or per-script with minimal deps?
- [ ] Phase 2: which Swarm node gets the container?
