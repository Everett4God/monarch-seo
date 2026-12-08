# Token Reduction Plan

**Status:** Phase 1 built (2026-12-08). Phase 2 not started.
**Date:** 2026-12-07, updated 2026-12-08

For setup and usage of the built scripts, see `docs/helper-scripts.md`.

Cut Claude token consumption by moving heavy data work (page fetching, HTML
parsing, CSV processing, API calls) into Python scripts that run locally and
hand Claude compact JSON summaries instead of raw data.

---

## Phase 1: Bundled scripts inside skills

Each script lives in a `scripts/` folder inside its skill:
`.claude/skills/<skill>/scripts/`. Claude calls the script, gets back a small
JSON summary, and works from that. Skills that share a script call it in the
owning skill's folder (page-reader owns the page, PSI, CrUX and Wayback
scripts; monthly-report owns the GSC and GA4 parsers).

### Scripts to build

| Script | Skill(s) it serves | What it does | Estimated token savings |
|---|---|---|---|
| `fetch-page.py` | `page-reader`, `unslopify`, `technical:schema-generator` | Playwright fetch → writes complete extraction to disk (full DOM text, all tags, all links, full schema blocks). Returns summary (~2-4 KB): verbatim title, meta tags, headings tree, visible text sample, schema markup, canonical, robots directives, render-time ms, JS-dependent content flag, plus `full_data_path`. | 90-95% per page |
| `parse-sf-export.py` | `technical:screaming-frog-reader` | Reads Screaming Frog CSV export → writes all rows with detected issues to disk (every affected URL, verbatim status codes and character counts). Returns summary: issue counts by severity, top 25 by impact, total affected URLs, `full_data_path`. Flags SF license-tier row cap in `source_limits`. | 80-90% (a 10K-row crawl CSV can be 5+ MB) |
| `gsc-export-parser.py` | `reporting:monthly-report`, `content:serp-analysis`, `content:content-gap`, `content:cannibalization-audit` | Reads GSC CSV/TSV export → writes all rows to structured JSON on disk (verbatim queries, URLs, exact clicks/impressions/position/CTR). Returns summary: top queries, position buckets, CTR by position band, movers, `full_data_path`. Flags "GSC export capped at 1,000 rows" in `source_limits` when row count hits 1,000. | 70-85% depending on row count |
| `ga4-export-parser.py` | `reporting:monthly-report` | Reads GA4 CSV export → writes all rows to disk. Returns summary: session/user/conversion totals (exact), MoM/YoY deltas (exact percentages), top pages by sessions, `full_data_path`. Flags GA4 sampling in `source_limits` when detected. | 70-80% |
| `psi-fetch.py` | `page-reader`, `reporting:monthly-report` | Calls PageSpeed Insights API → writes full Lighthouse JSON to disk. Returns summary: exact performance score, exact CWV values (LCP ms, INP ms, CLS), top 5 opportunities with exact savings estimates, `full_data_path`. Sets `source_limits` noting lab vs. field data source. | 95%+ (API returns ~50 KB JSON; script returns ~500 B) |
| `crux-fetch.py` | `reporting:monthly-report` | Calls CrUX API → writes full API response to disk. Returns summary: exact p75 values (LCP ms, INP ms, CLS), exact good/NI/poor percentages, form factor, `full_data_path`. Sets `source_limits`: "28-day rolling average" always, plus "low-traffic origin" when data is unavailable. | 95%+ |
| `wayback-fetch.py` | `page-reader`, `feed-update` | Calls Wayback Machine API → writes full snapshot list to disk. Returns summary: snapshot count, latest snapshot URL and exact timestamp, `full_data_path`. | Moderate (avoids fetching archived HTML) |

### How it works

1. Skill's SKILL.md says: "Run `python3 -I .claude/skills/<skill>/fetch-page.py <url>` and work from the JSON output."
2. Script writes the complete extraction to a file on disk and prints a compact JSON summary to stdout (including `full_data_path` and `source_limits`).
3. Claude works from the summary for initial analysis. When it needs exact data (to cite a specific URL, verify a number, or drill into an issue), it reads the relevant rows from the full file.
4. If the script fails (missing dependency, network error), Claude falls back to the current behavior (ask for pasted data or use Playwright directly).
5. Scripts have no Claude-specific dependencies. They use: `playwright`, `requests`, `csv`, `json`, `sys` - standard or pip-installable.

### Shared utilities

Built without a shared `scripts/lib/`. Each script carries its own small
output helper, so every skill folder works on its own and scripts run under
`python3 -I` (isolated mode, which ignores the script's folder on the import
path). HTML parsing uses Python's built-in `html.parser`, and API calls use
`urllib`.

### Dependencies

Standard library only, except Playwright for rendering in `fetch-page.py`.
`requirements.txt` at the repo root lists just `playwright`; run
`python3 -m playwright install chromium` after installing it. Without it,
`fetch-page.py` falls back to source HTML and says so.

---

## Free data sources to integrate

### PageSpeed Insights API v5

- **Endpoint:** `https://www.googleapis.com/pagespeedonline/v5/runPagespeed`
- **Free quota:** 25,000 queries/day, 400 per 100 seconds (per Google Cloud project). *Verify: the official get-started page did not state the quota inline as of 2026-12-07; check the Cloud Console quotas page.*
- **API key:** Required (free Google Cloud API key).
- **Returns:** Lighthouse performance score, Core Web Vitals (LCP, INP, CLS), lab data, field data (from CrUX), optimization opportunities.
- **Limits:** One URL per call. Mobile or desktop, not both - two calls per URL for both. Lab data only if no CrUX field data exists.
- **Script:** `psi-fetch.py` - takes URL + strategy (mobile/desktop), returns trimmed JSON.

### Chrome UX Report (CrUX) API

- **Endpoint:** `https://chromeuxreport.googleapis.com/v1/records:queryRecord`
- **Free quota:** 150 queries/minute per Google Cloud project, no daily cap stated. *Confirmed from official docs 2026-12-07.*
- **API key:** Required (same Google Cloud key as PSI).
- **Returns:** Real-user Core Web Vitals (p75 LCP, INP, CLS), good/needs-improvement/poor percentages, by origin or specific URL, by form factor.
- **Limits:** Data is 28-day rolling average. Only available for origins/URLs with enough traffic. No historical time-series (use CrUX BigQuery dataset for that - free tier of BigQuery covers small queries).
- **Script:** `crux-fetch.py` - takes origin or URL, returns trimmed JSON.

### Google Search Console API

- **Endpoint:** `https://www.googleapis.com/webmasters/v3/`
- **Free quota:** ~1,200 queries/day per project. *Verify current limits in Cloud Console.*
- **Auth:** OAuth 2.0 (not just an API key - requires consent flow). The GSC MCP connector handles this; the script would need a service account or saved refresh token.
- **Returns:** Search analytics (queries, pages, clicks, impressions, position, CTR), sitemaps, URL inspection.
- **Limits:** 25,000 rows per query max. 16 months of data. Sampling on high-volume properties.
- **Script:** Deferred to Phase 2 - OAuth complexity makes this better suited to a service or MCP connector. For now, the export fallback (CSV paste) is the path.

### Wayback Machine Availability API

- **Endpoint:** `https://archive.org/wayback/available?url=<url>`
- **Free quota:** No key required. Rate-limited but no published quota. *Could not verify current docs (404 on help page, archive.org blocked from fetch). Assume ~15 req/min based on community reports.*
- **Auth:** None.
- **Returns:** Whether a snapshot exists, closest snapshot URL and timestamp.
- **Limits:** Availability check only - getting the actual archived page requires a second fetch to `web.archive.org/web/<timestamp>/<url>`. No bulk API.
- **Script:** `wayback-fetch.py` - takes URL + optional date range, returns snapshot list as JSON.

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
  ├── /render   - Playwright page fetch → JSON summary
  ├── /psi      - PageSpeed Insights → trimmed JSON
  ├── /crux     - CrUX API → trimmed JSON
  ├── /wayback  - Wayback availability → JSON
  ├── /parse-sf - Upload SF CSV → issue summary JSON
  └── /parse-gsc - Upload GSC CSV → stats JSON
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
> or the team's own tool stack. If employer policy allows it, great - but
> verify first.

---

## Exact data rules

Every bundled script follows these four rules. Token savings come from
structure, not from dropping data.

### 1. Verbatim fields

Tags, URLs, status codes, character counts, and API metrics pass through
**unrounded and unparaphrased**. A title tag is the exact string from the
DOM, not a summary of it. A position is `4.7`, not "around 5." A status
code is `301`, not "a redirect." A CWV metric is `2847 ms`, not "about
3 seconds." Scripts never editorialize numeric or categorical values.

### 2. Full data on disk

Each script writes the **complete extraction** to a file (JSON or CSV in a
`script-output/` directory next to the input, or in a configured output
path) and returns a compact summary to stdout **plus that file's absolute
path**. Claude works from the summary for the initial analysis, and reads
exact rows from the full file when it needs to cite, compare, or drill
down. The summary is the index; the file is the source of truth.

**Output contract (every script):**
```json
{
  "summary": { ... },
  "full_data_path": "/absolute/path/to/complete-extraction.json",
  "row_count": 1247,
  "source_limits": null
}
```

### 3. Complete issue lists

Every affected URL, query, or row is **counted and saved in full** in the
on-disk file. The on-screen summary trims to a configurable sample (default:
top 25 by severity or impact), but the total count and the full file path
are always present so Claude can pull the rest when asked.

**Example:** A crawl with 142 missing-alt-text URLs returns a summary
showing the 25 worst plus `"total": 142` and the path to the file
containing all 142.

### 4. Source limits flagged

When the source data itself is sampled, truncated, or capped, the script's
output says so in a `source_limits` field. Claude surfaces this in every
deliverable that uses the data.

| Source | Limit to flag |
|---|---|
| GSC CSV export | "GSC export capped at 1,000 rows; full data requires the API" |
| GSC API | "GSC API returns max 25,000 rows per query; high-volume properties may be sampled" |
| GA4 export | "GA4 export subject to sampling on high-cardinality dimensions" |
| CrUX API | "CrUX data is a 28-day rolling average; not available for low-traffic origins" |
| Screaming Frog | "Crawl limited to [n] URLs by license tier" (detected from row count vs. config) |
| PageSpeed Insights | "Lab data from a single Lighthouse run; field data from CrUX (28-day p75)" |

If no limit applies, `source_limits` is `null`.

---

## Build order

1. **`scripts/lib/` shared utilities** - HTML summarizer, CSV summarizer, API helpers
2. **`fetch-page.py`** - biggest token saver, used by multiple skills
3. **`psi-fetch.py` + `crux-fetch.py`** - free APIs, low complexity
4. **`parse-sf-export.py`** - high token savings on crawl data
5. **`gsc-export-parser.py` + `ga4-export-parser.py`** - export parsers
6. **`wayback-fetch.py`** - nice-to-have
7. **Update SKILL.md files** to call scripts and fall back gracefully
8. **Phase 2 service** - after Phase 1 scripts are stable and tested

---

## Open questions

- [ ] Confirm PSI API free quota (25K/day) in Cloud Console
- [ ] Confirm Wayback Machine rate limits from current docs
- [x] Decide: should scripts live in `scripts/` at repo root or inside each skill's directory? Inside each skill's directory (decided 2026-12-08).
- [x] Decide: `requirements.txt` at root, or per-script with minimal deps? Root, Playwright only; everything else is standard library.
- [ ] Phase 2: which Swarm node gets the container?
