---
name: technical-audit
description: Structured walkthrough of a site's technical SEO health - 10 sections with data-availability gate. Orchestrates crawl data, GSC, PSI, and page-reader into a single prioritized deliverable.
---

# Technical SEO Audit

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Screaming Frog crawl (MCP or export), Search Console, PageSpeed Insights, Chrome UX Report, page-reader.

Structured walkthrough of a site's technical SEO health. The audit
orchestrates data from existing skills and tools, sequences the checks,
and assembles findings into a single prioritized deliverable.

Designed to walk the operator through the audit step by step - each
section explains what's being checked, why it matters, and what data
is needed. If the operator is building the audit themselves, Monarch
acts as a guide. If Monarch has the data and connectors, it runs the
checks directly.

## Trigger

- "Run a technical audit on [site]"
- "Technical SEO audit for [URL]"
- "Walk me through a tech audit"
- "What's wrong with this site technically?"

## Inputs

**Required:**
- Target site URL (homepage or domain)

**Strongly recommended (the audit is much better with these):**
- Screaming Frog crawl export (CSV) - the single most useful input
- Google Search Console access or export

**Optional (adds depth to specific sections):**
- Google Analytics access or export
- PageSpeed Insights data (or API key - the audit can fetch it)
- Server access logs (for crawl analysis)
- Previous audit findings (to track what's been fixed)

## Process overview

The audit runs through 10 sections in order. Each section:
1. Explains what's being checked and why
2. Lists the data needed and where to get it
3. Runs the checks (or walks the operator through them)
4. Records findings with severity and recommended fix
5. Moves to the next section

If data for a section isn't available, the audit notes it as
"Not assessed - [data source] not available" and moves on. A partial
audit is better than no audit.

## Data-availability gate

Before starting any section, determine what data is available. This
gate controls which sections run and which are skipped - the model
does not need to figure this out per-section.

**Step 1: Check what's available**

| Source | Check for | How to detect |
|---|---|---|
| SF crawl export | CSV/XLSX uploaded or pasted | Operator provided it. Run `parse-sf-export.py` (screaming-frog-reader) on CSVs |
| SF MCP | Screaming Frog MCP tools present | Tool detection |
| GSC access | GSC MCP tools or export provided | Tool detection or upload |
| PSI API | `psi-fetch.py` runs without a key on a shared quota; `MONARCH_GOOGLE_KEY` makes it reliable | Run the script; an HTTP 429 error means the shared quota is used up |
| CrUX API | `MONARCH_GOOGLE_KEY` in env | Check env vars |
| Playwright | Default browser once set up (see CONNECTORS.md) | Tool detection |
| page-reader | Always available (uses Playwright) | Skill is built-in |

**Step 2: Map data to sections**

Use this table to determine which sections can run. Check the row for
each data source that's available, then run only the sections marked.

```
                        | §1  | §2  | §3  | §4  | §5  | §6  | §7  | §8  | §9  | §10 |
                        |Crawl|Index|Arch |Speed|Mobi |HTTPS|OnPg |Schma|Redir|Intl |
SF crawl/MCP            | ✓   | ✓   | ✓   |     |     | ✓   | ✓   |     | ✓   | ✓   |
GSC access/export       |     | ✓   |     |     |     |     |     |     |     |     |
PSI API                 |     |     |     | ✓   |     |     |     |     |     |     |
CrUX API                |     |     |     | ✓   |     |     |     |     |     |     |
Playwright (browser)    | ✓*  |     |     | ✓*  | ✓   | ✓   |     | ✓   |     |     |
page-reader             |     |     | ✓*  |     | ✓   |     |     | ✓   |     | ✓*  |
```

`✓` = primary data source for that section
`✓*` = partial - can run some checks but not all

**Step 3: Tell the operator what's available**

Present one checklist:
```
Available: [list with checkmarks]
Missing: [list - with one-line export instructions per item]

Sections I can run: [list section numbers and names]
Sections skipped (no data): [list - one line each with what's needed]
```

**Step 4: Run available sections only**

Skip sections with no data source. Don't apologize. Don't explain what
would be possible with more data. Just note "Not assessed - [source]
not available" in the output and move to the next available section.

If only Playwright is available (no SF, no GSC, no PSI): the audit
is limited to sections 5 (mobile), 6 (HTTPS), and 8 (structured data)
with partial coverage on sections 1 and 4. State this upfront and
offer to run a focused audit on those sections rather than a full 10.

---

## Section 1: Crawlability

**What:** Can search engines find and access all important pages?

**Data needed:** Screaming Frog crawl export (or live crawl via MCP),
robots.txt file, XML sitemap(s)

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Robots.txt accessible | Fetch /robots.txt - 200 response | Critical |
| Robots.txt not blocking important pages | Parse rules, cross-reference with sitemap | Critical |
| XML sitemap exists and is valid | Fetch sitemap URL(s), validate format | High |
| Sitemap URLs return 200 | Check status codes of sampled sitemap URLs | High |
| Sitemap in robots.txt | Check robots.txt for Sitemap: directive | Medium |
| No sitemap/robots conflicts | URLs in sitemap not blocked by robots.txt | Critical |
| Crawl depth ≤ 3 clicks from home | SF export: check crawl depth distribution | Medium |
| No orphan pages | Pages in sitemap but not found by crawling | Medium |
| Crawl budget signals | Large sites: check for crawl traps, faceted nav, parameter URLs | Medium |

**Skills used:** `screaming-frog-reader` (crawl data), `page-reader`
(live robots.txt/sitemap fetch when no SF export)

---

## Section 2: Indexation

**What:** Are the right pages indexed, and are the wrong pages excluded?

**Data needed:** GSC Index Coverage report or export, SF crawl export

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Index coverage overview | GSC: indexed vs. excluded pages, error breakdown | High |
| Noindex on important pages | SF export: pages with noindex that should be indexed | Critical |
| Missing noindex on thin/utility pages | Pages like /thank-you, /cart, /search that shouldn't be indexed | Medium |
| Canonical tag audit | SF export: self-referencing canonicals, cross-domain canonicals, missing canonicals | High |
| Canonical conflicts | Pages where canonical points to a different URL - intentional or error? | High |
| Duplicate content | SF export: duplicate titles, duplicate content (near-duplicate detection) | Medium |
| URL parameter handling | Check for parameter-based duplicates (?sort=, ?page=, ?filter=) | Medium |
| Index bloat | Total indexed pages (GSC) vs. expected page count - are junk pages indexed? | Medium |

**Skills used:** `screaming-frog-reader`, GSC connector or export

---

## Section 3: Site Architecture & Internal Linking

**What:** Is the site structured logically? Can users and crawlers
navigate it efficiently?

**Data needed:** SF crawl export (internal linking data), sitemap

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Click depth distribution | SF export: how many clicks from homepage to each page | Medium |
| Pages > 3 clicks deep | List pages requiring 4+ clicks - these get less crawl priority | Medium |
| Internal link distribution | Identify pages with very few inbound internal links | Medium |
| Orphan pages | Pages with zero internal links (found only via sitemap or direct URL) | High |
| Broken internal links | SF export: internal links returning 4xx/5xx | High |
| Redirect chains in internal links | Internal links pointing to redirects instead of final URLs | Medium |
| Navigation structure | Is the main nav crawlable? JS-rendered nav issues? | High |
| Breadcrumb implementation | Present, correct hierarchy, schema markup | Low |
| Pagination | rel=next/prev (deprecated but still used), load-more patterns, infinite scroll | Low |

**Skills used:** `screaming-frog-reader`, `page-reader` (nav and
breadcrumb visual check)

---

## Section 4: Page Speed & Core Web Vitals

**What:** Do pages load fast enough for users and meet Google's CWV
thresholds?

**Data needed:** PageSpeed Insights API, CrUX API, or manual PSI checks

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| LCP (Largest Contentful Paint) | Field data (CrUX) or lab data (PSI). Target: ≤ 2.5s | High |
| INP (Interaction to Next Paint) | Field data (CrUX) or lab data (PSI). Target: ≤ 200ms | High |
| CLS (Cumulative Layout Shift) | Field data (CrUX) or lab data (PSI). Target: ≤ 0.1 | High |
| Performance score | PSI Lighthouse score for mobile and desktop | Medium |
| Top opportunities | PSI: largest savings opportunities (images, JS, CSS) | Medium |
| Mobile vs. desktop gap | Compare CWV between mobile and desktop - mobile is what Google uses | Medium |
| Page weight | Total page size - flag pages over 3 MB | Medium |
| Image optimization | Oversized images, missing modern formats (WebP/AVIF), missing dimensions | Medium |
| Render-blocking resources | CSS/JS that blocks initial render | Medium |

**Skills used:** page-reader's `psi-fetch.py` and `crux-fetch.py`
(`.claude/skills/page-reader/scripts/`),
`page-reader` (visual load inspection), `screaming-frog-reader` (page
size and image data from crawl)

**Note for operator:** If no API key is available, Monarch can walk you
through running PageSpeed Insights manually for key pages and pasting
the results. Prioritize: homepage, top 5 landing pages by traffic,
one page per template type.

---

## Section 5: Mobile Usability

**What:** Does the site work correctly on mobile devices?

**Data needed:** Playwright, PSI mobile results, GSC Mobile
Usability report

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Viewport meta tag | Check for `<meta name="viewport">` with correct settings | Critical |
| Responsive design | Playwright: render at 375px width, check for horizontal scroll | High |
| Tap target sizing | Elements too small or too close together on mobile | Medium |
| Font sizing | Text too small to read without zooming on mobile | Medium |
| Content parity | Same content served on mobile and desktop (or acceptable differences) | High |
| Mobile-first indexing | Google uses mobile version - is mobile content complete? | High |
| Intrusive interstitials | Popups or overlays that block mobile content | Medium |

**Skills used:** `page-reader` (mobile viewport rendering), PSI mobile
results

---

## Section 6: HTTPS & Security

**What:** Is the site secure and are there any mixed-content or
certificate issues?

**Data needed:** SF crawl export, live page checks

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| HTTPS everywhere | All pages served over HTTPS | Critical |
| HTTP → HTTPS redirects | HTTP versions redirect to HTTPS with 301 | High |
| Mixed content | HTTPS pages loading HTTP resources (images, scripts, CSS) | High |
| Certificate validity | SSL cert valid, not expired, correct domain | Critical |
| HSTS header | Strict-Transport-Security header present | Low |
| Security headers | X-Content-Type-Options, X-Frame-Options (note: SEO-adjacent, not core) | Low |

**Skills used:** `screaming-frog-reader` (protocol and mixed content
from crawl), `page-reader` (live certificate and header checks)

---

## Section 7: On-Page SEO Elements

**What:** Are title tags, meta descriptions, H1s, and other on-page
elements properly implemented?

**Data needed:** SF crawl export

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Missing title tags | Pages with no title tag | High |
| Title length | Titles over 60 characters (truncation risk) | Medium |
| Duplicate titles | Multiple pages with the same title | High |
| Missing meta descriptions | Pages with no meta description | Medium |
| Meta description length | Over 155 characters | Low |
| Duplicate meta descriptions | Multiple pages with the same description | Medium |
| Missing H1 | Pages with no H1 tag | Medium |
| Multiple H1s | Pages with more than one H1 | Low |
| Duplicate H1s | Different pages with the same H1 | Medium |
| Image alt text | Images missing alt attributes | Medium |
| Heading hierarchy | H2s without H1, skipped levels (H1 → H3) | Low |

**Skills used:** `screaming-frog-reader` (all of this comes from the
crawl export), `title-meta-optimizer` (for fixing what's found)

**Handoff:** When this section finds issues, offer to run
`title-meta-optimizer` on the affected URLs to produce recommended
rewrites.

---

## Section 8: Structured Data

**What:** Is schema markup implemented correctly and are rich result
opportunities being captured?

**Data needed:** Live page rendering, `references/google/schema-registry.md`

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Schema present | Does the page have any JSON-LD or microdata? | Medium |
| Schema valid | Does the markup validate against schema.org? | High |
| Required fields present | Google's required fields for rich result eligibility | High |
| Recommended fields present | Google's recommended fields (not required but improve display) | Low |
| Schema matches page content | Does the markup describe what's actually on the page? | High |
| Rich result eligibility | Based on schema-registry.md: which types are eligible? | Medium |
| Deprecated types | Schema types that no longer produce rich results (e.g., FAQ - deprecated May 2026, but schema still valid) | Low |

**Skills used:** `schema-generator` (audit mode), `page-reader` (live
schema extraction), `references/google/schema-registry.md`

**Handoff:** When opportunities are found, offer to run
`schema-generator` to produce the JSON-LD.

---

## Section 9: Redirects

**What:** Are redirects clean, efficient, and preserving link equity?

**Data needed:** SF crawl export

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Redirect chains | Chains of 2+ redirects (A → B → C) | High |
| Redirect loops | Infinite redirect cycles | Critical |
| 302s that should be 301s | Temporary redirects on permanent moves | Medium |
| Redirect to non-200 | Redirects landing on 4xx or 5xx | High |
| Internal links to redirects | Links within the site pointing to URLs that redirect | Medium |
| HTTP → HTTPS redirect method | Should be 301, not 302 | High |
| www/non-www consistency | One version redirects to the other consistently | Medium |
| Trailing slash consistency | /page and /page/ - one should redirect to the other | Low |

**Skills used:** `screaming-frog-reader` (redirect data from crawl)

**Handoff:** When a migration or large redirect cleanup is needed, offer
to run `redirect-mapper` to build the redirect map.

---

## Section 10: International SEO (if applicable)

**What:** For multi-language or multi-region sites - are hreflang tags
and language targeting set up correctly?

**Skip this section** if the site serves a single language in a single
region. Note in the audit: "International SEO: Not applicable - single
language/region site."

**Data needed:** SF crawl export (hreflang data), live page checks

**Checks:**

| Check | How | Severity if failing |
|---|---|---|
| Hreflang tags present | Pages serving multiple languages have hreflang | High |
| Self-referencing hreflang | Each page includes a hreflang pointing to itself | High |
| Return tags | If page A hreflangs to page B, page B hreflangs back to A | High |
| x-default tag | A default/fallback version is specified | Medium |
| Language codes valid | ISO 639-1 language codes, optionally with ISO 3166-1 region | Medium |
| Hreflang in sitemap vs. on-page | Consistent between both methods if both are used | Medium |
| Content matches language tag | The page content actually matches the declared language | High |
| Canonical + hreflang conflicts | Canonical pointing to a different language version (breaks hreflang) | Critical |

**Skills used:** `screaming-frog-reader` (hreflang data from crawl),
`page-reader` (live hreflang tag extraction)

---

## Output format

Deliver the audit using the team's blueprint if one exists (check
`blueprint-technical-audit.md` or `blueprint-audit.md` in project
knowledge). If no blueprint exists, ask: "Do you have a technical audit
template I can learn from?" Only fall back to the built-in format below
if there is no existing template.

### Built-in format (fallback)

**Deliverable:** Excel workbook (.xlsx) via Microsoft connector, with
a companion summary document.

**Workbook tabs:**

| Tab | Content |
|---|---|
| Summary | Executive summary: total issues by severity, top 5 priorities, overall health score |
| Crawlability | All crawlability findings |
| Indexation | All indexation findings |
| Architecture | Site structure and internal linking findings |
| Page Speed | CWV data and speed findings |
| Mobile | Mobile usability findings |
| Security | HTTPS and security findings |
| On-Page | Title, meta, H1, alt text findings |
| Structured Data | Schema markup findings |
| Redirects | Redirect findings |
| International | Hreflang findings (if applicable) |
| All Issues | Master list: every finding, all tabs combined, sortable |

**Columns on each tab:**

| Column | Content |
|---|---|
| Issue | What's wrong (specific, not generic) |
| Severity | Critical / High / Medium / Low |
| URL(s) Affected | Specific URLs or "site-wide" |
| Count | Number of affected URLs |
| Current State | What it is now (verbatim - exact title, exact status code, exact value) |
| Recommendation | What to do, specifically |
| Impact | Expected benefit of fixing (ranking, crawl efficiency, UX, rich results) |
| Notes | Additional context, caveats, related issues |

**All Issues tab:** Every finding from every section in one flat list,
sorted by severity (Critical first), then by count of affected URLs.
This is the working checklist the team uses to track fixes.

**Summary tab includes:**
- Health score breakdown by section (simple: issues found / checks run)
- Issue count by severity: Critical, High, Medium, Low
- Top 5 priority fixes with expected impact
- Data sources used and any sections not assessed
- Date of audit and site URL

### Companion summary

A short text summary (1-2 pages) covering:
- Overall site health assessment (1 paragraph)
- Top 3-5 priority items with why they matter
- Quick wins (easy fixes with meaningful impact)
- What's working well (don't just report problems)
- Recommended next steps in priority order

## Severity definitions

| Severity | Meaning | Examples |
|---|---|---|
| Critical | Prevents indexing or causes major ranking/UX damage. Fix immediately. | Robots.txt blocking site, redirect loops, noindex on key pages, no HTTPS |
| High | Significant negative impact on rankings, crawl efficiency, or UX. Fix within 1-2 weeks. | Missing titles on key pages, broken internal links, redirect chains, CWV failures |
| Medium | Moderate impact. Fix within the current work cycle. | Duplicate metas, thin content signals, 302s that should be 301s, missing alt text |
| Low | Minor or best-practice items. Fix when convenient. | Heading hierarchy issues, missing HSTS, breadcrumb improvements |

## Walkthrough mode

When the operator is building the audit themselves (not asking Monarch
to run it end-to-end), Monarch acts as a guide:

1. **Explain the section:** What we're checking and why it matters
2. **Tell them what data to get:** Exact steps to pull the export or
   run the check, with screenshots or tool-specific instructions from
   `references/tools/`
3. **Interpret the results:** When they paste or upload the data, Monarch
   analyzes it and identifies findings
4. **Record findings:** Monarch builds the deliverable as they go
5. **Suggest next steps:** After each section, suggest what to look at
   next and whether any findings warrant deeper investigation

This mode makes the audit educational - the operator learns what to
look for, not just what Monarch found.

## Lite mode

When lite mode is active:
- Skip the companion summary document
- Skip section explanations ("What" and "Why it matters")
- Deliver the Excel workbook only: All Issues tab + Summary tab
- Each finding is one row: Issue | Severity | URL(s) | Count | Recommendation
- No walkthrough mode - data in, findings out

## Execution rules
- **Don't explain the audit process.** The operator didn't ask how audits
  work. Start with Section 1 checks and move through the sections.
- **Don't explain what each section checks.** The check table says it.
  Skip the narrative wrapper unless walkthrough mode is active.
- **Report findings as data, not paragraphs.** "17 pages missing title
  tags" - not "It appears that some pages may benefit from title
  optimization." Numbers, not hedging.
- **One row per finding.** Don't combine findings into narrative
  paragraphs. Each issue is a separate row in the output.
- **State what's missing, then move on.** "Section 4 not assessed - no
  PSI data." One line. Don't apologize or explain what could have been
  done with the data.

## Writing quality

All narrative text follows the `writing-style` skill rules. Findings
are written straight - no filler, no vague language. "17 pages are
missing title tags" not "some pages may benefit from title optimization."

**Check style-feedback.md.** The operator's saved writing preferences
apply to all audit narratives and the executive summary.

## Source limits

Always note the data source and its limitations:
- SF crawl: "Crawl of [n] URLs on [date]. Limited to pages reachable
  from [starting URL] within [n] levels."
- GSC export: "GSC data for [date range]. Export limited to 1,000 rows."
- PSI: "Lab data from a single Lighthouse run on [date]. Field data
  from CrUX (28-day rolling average)."
- Manual checks: "Spot-checked on [n] pages. Full-site verification
  requires a crawl."
