---
name: log-file-analysis
description: Analyze server access logs for SEO crawl behavior - bot crawl frequency, status code distribution, crawl waste, budget health. Takes raw logs or Screaming Frog log analyzer exports and produces prioritized crawl optimization recommendations.
---

# Log File Analysis

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: server access logs or a Screaming Frog Log File Analyser export.

Analyze server logs to understand how search engine bots crawl the
site - what they're hitting, what they're missing, what they're
wasting time on, and what to do about it.

## Trigger

- "Analyze these server logs for crawl behavior"
- "How is Googlebot crawling our site?"
- "Crawl budget analysis from logs"
- "Check bot activity in these access logs"
- Called by technical-audit when crawl budget concerns are identified

## Inputs

**Required:**
- Server access logs in any standard format:
  - Apache Combined/Common log format
  - Nginx access log format
  - CSV/TSV export from Screaming Frog Log File Analyser
  - Any format with: timestamp, URL, status code, user agent

**Large log handling:** Raw server logs can be massive. If the
operator provides a full log file, tell them to pre-filter to bot
traffic before analysis:

```
# Apache/Nginx - extract Googlebot + Bingbot requests
grep -E '(Googlebot|bingbot|Googlebot-Image|AdsBot-Google|APIs-Google)' access.log > bot-requests.log

# Count lines to estimate size
wc -l bot-requests.log
```

If the filtered file is still too large (>100K lines), suggest
sampling by date range.

**Strongly recommended:**
- XML sitemap (for expected-vs-actual crawl comparison)
- GSC crawl stats export (for correlation with log data)
- Robots.txt (to check if blocks match crawl patterns)

**Optional:**
- Screaming Frog crawl export (indexability status per URL)
- Rankings or GSC performance data (to correlate crawl frequency
  with ranking importance)

## Process

### Part A: Parse and tabulate (mechanical)

**A1. Identify bots and date range**

Parse the log to identify:

```
| Bot | User agent string | Requests | % of bot traffic |
|---|---|---|---|
| Googlebot | Mozilla/5.0 (compatible; Googlebot/2.1; ...) | [n] | [%] |
| Googlebot Mobile | Mozilla/5.0 (Linux; Android 6.0.1; ...) | [n] | [%] |
| Googlebot-Image | Googlebot-Image/1.0 | [n] | [%] |
| Bingbot | Mozilla/5.0 (compatible; bingbot/2.0; ...) | [n] | [%] |
| Other bots | [list] | [n] | [%] |

Date range: [earliest] to [latest]
Total bot requests: [n]
Days covered: [n]
Average daily bot requests: [n]
```

**A2. Status code distribution**

```
| Status | Count | % | Top URLs |
|---|---|---|---|
| 200 | [n] | [%] | [top 3 URLs by frequency] |
| 301 | [n] | [%] | [top 3] |
| 302 | [n] | [%] | [top 3] |
| 304 | [n] | [%] | - |
| 404 | [n] | [%] | [top 5 - these matter most] |
| 410 | [n] | [%] | [top 3] |
| 500 | [n] | [%] | [top 5 - server errors are urgent] |
| 503 | [n] | [%] | [top 3] |
```

Flag: >5% non-200 responses to bots is a concern. >1% 5xx is
urgent.

**A3. Crawl frequency by URL section**

Group URLs by path prefix to show which site sections get the
most bot attention:

```
| Section | Requests | % | Unique URLs | Avg crawl/URL/day |
|---|---|---|---|---|
| /blog/ | [n] | [%] | [n] | [n] |
| /products/ | [n] | [%] | [n] | [n] |
| / (homepage) | [n] | [%] | 1 | [n] |
| /category/ | [n] | [%] | [n] | [n] |
| [parameters] ?page=, ?sort=, etc. | [n] | [%] | [n] | [n] |
```

**A4. Crawl waste identification**

Crawl waste = bot requests spent on URLs that shouldn't be crawled
or don't return useful content. Flag each type:

```
| Waste type | Requests | % of total | Example URLs |
|---|---|---|---|
| Parameter URLs (?page=, ?sort=, ?filter=) | [n] | [%] | [examples] |
| Faceted navigation | [n] | [%] | [examples] |
| Paginated archives (/page/2, /page/3...) | [n] | [%] | [examples] |
| Crawled but noindexed | [n] | [%] | [examples - if indexability data available] |
| Crawled but redirecting | [n] | [%] | [examples] |
| Crawled but 404ing | [n] | [%] | [examples] |
| Internal search results (?s=, ?q=) | [n] | [%] | [examples] |
| Resource files (CSS/JS/fonts) | [n] | [%] | - |

Total crawl waste: [n] requests ([%] of bot traffic)
```

**A5. Sitemap coverage (if sitemap provided)**

Compare URLs in the sitemap against URLs bots actually crawled:

```
URLs in sitemap: [n]
URLs in sitemap that bots crawled: [n] ([%])
URLs in sitemap NOT crawled by bots: [n] ([%]) - discovery issue
URLs crawled by bots NOT in sitemap: [n] - orphan/unlisted pages
```

---

### Part B: Assess and recommend (reasoning)

**B1. Crawl budget health assessment**

Based on Part A data:

```
**Crawl efficiency:** [healthy / moderate waste / significant waste]
- Useful crawls (200 on indexable content): [n] ([%])
- Wasted crawls: [n] ([%])
- Efficiency ratio: [useful / total]

**Crawl distribution:** [balanced / skewed]
- Are important sections getting enough crawl attention?
- Are low-value sections consuming disproportionate crawl budget?

**Crawl frequency vs. importance:**
- High-importance pages crawled <1x/day: [list - these need attention]
- Low-importance pages crawled >5x/day: [list - wasting budget]
```

**B2. Correlate with rankings (if data available)**

If GSC or ranking data is provided:
- Do high-crawl-frequency pages rank better?
- Are there important pages with low crawl frequency AND poor rankings?
- Do pages with high 404/redirect rates correlate with ranking drops?

**B3. Recommendations**

Prioritized by impact on crawl efficiency:

```
**Priority 1: [category]**
Issue: [what's happening]
Impact: [n] wasted requests/day ([%] of budget)
Fix: [specific action - exact robots.txt rule, URL parameter
handling in GSC, canonical tag, etc.]
Risk: [what could go wrong if implemented incorrectly]

**Priority 2: ...**
```

---

## Output format

**Full mode:**

```
## Log File Analysis: [site]

**Log period:** [date range]
**Total bot requests:** [n] over [n] days
**Bots detected:** [list with request counts]
**Crawl efficiency:** [%] useful, [%] waste

### Bot summary
[Table from A1]

### Status codes
[Table from A2]

### Crawl distribution
[Table from A3]

### Crawl waste
[Table from A4]
Total waste: [n] requests ([%])

### Sitemap coverage
[Table from A5, if available]

### Crawl budget assessment
[B1 assessment]

### Recommendations
[B3 prioritized list]
```

**Lite mode:**

```
**Period:** [dates] | **Bot requests:** [n] | **Efficiency:** [%]

**Waste breakdown:**
| Type | Requests | % | Fix |
|---|---|---|---|
| [type] | [n] | [%] | [one-line fix] |

**Top issues:**
1. [issue] - [impact] - [fix]
2. [issue] - [impact] - [fix]
```

## Execution rules
- **Parse first, then assess.** Don't skip Part A tables to jump
  to recommendations.
- **Don't process raw logs line-by-line in output.** Aggregate and
  summarize. The operator doesn't want to see 50K individual log
  entries.
- **Provide the pre-filter commands.** If the operator gives you a
  massive raw log, give them the grep command to extract bot traffic
  rather than trying to process the full file.
- **Group by section, not individual URLs.** /blog/post-1 and
  /blog/post-2 are both /blog/. Present section-level patterns.

## Rules
- **Never recommend robots.txt blocks without explaining the
  tradeoff.** Blocking a URL from crawling doesn't remove it from
  the index (use noindex for that). Blocking prevents Google from
  seeing a noindex tag. These are different tools for different
  problems.
- **Blocking orphan pages ≠ fixing orphan pages.** If bots are
  crawling pages not in the sitemap, the fix might be adding
  internal links or removing the pages - not just blocking the
  crawl.
- **Bot identification must be accurate.** Googlebot has specific
  user agent strings. Don't count non-Google bots as Googlebot.
  Don't count AdsBot-Google as organic Googlebot.
- **Crawl budget matters at scale.** For small sites (<10K pages),
  crawl budget is rarely a real issue. Note when the site is small
  enough that crawl optimization has diminishing returns.
- **Log data is a sample.** Access logs capture requests to that
  server. CDN-cached responses, DNS-level blocks, and robots.txt
  blocks don't appear. Note these limitations.
- **Check style-feedback.md.** Writing preferences apply to any
  narrative sections.
