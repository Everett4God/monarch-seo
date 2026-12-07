---
name: screaming-frog-reader
description: Ingest Screaming Frog crawl CSV exports and return prioritized, actionable fixes grouped by severity and impact.
---

# Screaming Frog Export Reader

## When to use
- "Here's a Screaming Frog export" / "read this crawl"
- When the operator pastes or uploads CSV data from a Screaming Frog crawl
- When technical-audit needs crawl data and no MCP/CLI connection is available
- When the operator exports specific tabs (Response Codes, Page Titles, etc.)

## Connectors used
- **Screaming Frog MCP** (if available) — preferred; queries the spider directly
- **CSV export** — standard fallback; operator provides the file

If the MCP is connected, offer to pull data live instead of reading an export.
See `CONNECTORS.md` for setup.

## Accepted inputs
- Full crawl CSV export (Internal All tab)
- Tab-specific exports: Response Codes, Page Titles, Meta Descriptions, H1, H2,
  Images, Canonicals, Directives, Hreflang, Structured Data, Sitemaps
- Multiple files from the same crawl (merge by URL)
- Pasted CSV data

## Process

### 1. Identify the export type
Read the column headers to determine which Screaming Frog tab(s) are present.

**Common column signatures:**
- Internal All: Address, Status Code, Status, Indexability, Title 1, Meta Description 1...
- Response Codes: Address, Status Code, Status, Redirect URL...
- Page Titles: Address, Title 1, Title 1 Length, Title 1 Pixel Width...
- Images: Address, Alt Text, Alt Text Length...

### 2. Run issue detection
Scan every row for issues, organized by category:

**Critical (fix immediately):**
- 5xx server errors
- Redirect loops (URL redirects to itself or circular chain)
- Blocked by robots.txt but in sitemap
- noindex on pages that should be indexed
- Canonical pointing to non-200 URL
- Hreflang pointing to non-200 or non-canonical URL

**High priority (fix soon):**
- 4xx broken internal links (source page → broken destination)
- Redirect chains (3+ hops)
- Missing titles or meta descriptions on indexable pages
- Duplicate titles across indexable pages
- Duplicate meta descriptions across indexable pages
- Missing H1 on indexable pages
- Multiple H1 tags
- Canonical conflicts (page A canonicals to B, B doesn't canonical to itself)
- Mixed content (HTTP resources on HTTPS pages)
- Images missing alt text (high-traffic pages prioritized)

**Medium priority (schedule fix):**
- 302 temporary redirects that should be 301
- Title too long (>60 chars) or too short (<30 chars)
- Meta description too long (>160 chars) or too short (<70 chars)
- Thin content (low word count on indexable pages)
- Orphan pages (no internal links pointing to them, if inlinks data present)
- Large page size (>3MB)
- Slow response time (>1s)

**Low priority (optimize when possible):**
- Non-descriptive alt text ("image1.jpg", "photo", "logo")
- Excessive URL parameters
- URLs with uppercase characters
- Non-www/www inconsistency (if both present)

### 3. Quantify and prioritize
For each issue category:
- **Count:** How many URLs are affected
- **Sample:** Show 3-5 example URLs (not the full list)
- **Impact:** Why this matters for SEO
- **Fix:** Specific action to take

### 4. Produce the report

```
## Crawl Analysis: [site URL or domain]

**Source:** Screaming Frog export ([date if available])
**URLs analyzed:** [count]
**Issues found:** [count] across [count] categories

---

### Critical ([count] issues)

#### [Issue type] — [count] URLs
**Impact:** [why this matters]
**Examples:**
- [URL] — [specific issue]
- [URL] — [specific issue]
- [URL] — [specific issue]
**Fix:** [specific action]

---

### High priority ([count] issues)
...

### Medium priority ([count] issues)
...

### Low priority ([count] issues)
...

---

### Summary
| Priority | Issues | URLs affected |
|---|---|---|
| Critical | [count] | [count] |
| High | [count] | [count] |
| Medium | [count] | [count] |
| Low | [count] | [count] |

### Recommended next steps
1. [most impactful fix first]
2. [second]
3. [third]
```

### 5. Offer deeper dives
After the overview, offer:
- "Want me to export the full list of [issue type] URLs?"
- "Should I build a redirect map for the broken links?"
  (→ calls redirect-mapper)
- "Want me to check the schema on these pages?"
  (→ calls schema-generator with page-reader)

## Export fallback integration
When the operator doesn't have Screaming Frog but needs a crawl:
- Recommend Screaming Frog's free version (up to 500 URLs) with export steps
- Or use Playwright to crawl a smaller site manually (flag: limited vs. full crawl)
- Or accept a Firecrawl site map export as an alternative input

## Rules
- **Never invent data.** Report only what the export contains. If a column is
  missing, say "this export doesn't include [data] — export the [tab] tab to
  get it."
- **Prioritize by impact, not by count.** 3 broken links on high-traffic pages
  matter more than 50 broken links on orphan pages.
- **Show examples, not everything.** The report shows 3-5 examples per issue.
  Offer to export the full list if needed.
- **Date the crawl.** If the export has a date, state it. If not, ask. Crawl
  data is a snapshot — stale data produces stale recommendations.
- **Flag what's missing.** If the export is a single tab, say what can't be
  assessed from it and suggest which additional tabs to export.
