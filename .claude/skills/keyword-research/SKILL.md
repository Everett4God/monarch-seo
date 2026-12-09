---
name: keyword-research
description: Build a keyword map from tool exports, GSC data, or seed keywords - cluster by topic, classify intent, assign to URLs, and prioritize. Produces the keyword mapping that content-brief, content-gap, cannibalization-audit, internal-linking, and title-meta-optimizer all consume.
---

# Keyword Research & Mapping

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Semrush or Ahrefs keyword data, Search Console queries, seed keywords.

Build the keyword map that every other content skill depends on.
Takes raw keyword data and produces a structured mapping: which
keywords target which URLs, at what priority, with what intent.

This skill produces the input. The others consume it.

## Trigger

- "Build a keyword map for [site/section/topic]"
- "What keywords should we target?"
- "Map these keywords to our pages"
- "Keyword research for [topic/product/service]"
- "Here's our SEMrush export - build the map"
- Any time a skill asks for a keyword mapping and none exists

## Inputs

**Required (at least one):**
- Keyword export from SEMrush, Ahrefs, or similar (CSV/XLSX/pasted)
- GSC query data (Performance → Export)
- Seed keyword list (manual - operator provides topics or terms)

**Strongly recommended:**
- Site crawl or sitemap (needed to match keywords to existing URLs)
- Current ranking data (GSC positions or rank tracker export - shows
  where you already rank)

**Optional:**
- Competitor keyword data (SEMrush/Ahrefs - shows what competitors
  rank for that you don't)
- Business priority context ("we care most about [product category]")
- Existing keyword mapping (to update rather than build from scratch)

## Process

### Part A: Build the keyword universe (mechanical)

**A1. Import and clean**

From whatever source is provided:

```
For each keyword:
  → Normalize: lowercase, trim whitespace, collapse duplicates
  → Record: keyword, search volume (MSV), current position (if known),
    source (GSC/SEMrush/Ahrefs/manual)
  → Remove: branded competitor terms, irrelevant verticals, zero-MSV
    terms with no strategic value
```

```
Raw keywords imported: [n]
After cleaning: [n] ([n] duplicates, [n] irrelevant, [n] branded)
Sources: [list with counts per source]
```

**A2. Cluster by topic**

Group keywords into topic clusters:

- **Root term grouping:** Keywords sharing a root (e.g., "seo audit",
  "seo audit checklist", "seo audit tools", "how to do an seo audit")
- **SERP overlap grouping:** Keywords where the same URLs rank in top
  10 for multiple terms (from tool data - these are the same topic in
  Google's view)
- **Intent grouping:** Keywords asking the same question differently
  ("best seo tools" / "top seo software" / "seo tool comparison")

```
| Cluster | Keywords | Total MSV | Top keyword | Intent |
|---|---|---|---|---|
| [name] | [n] | [sum] | [highest-vol keyword] | [info/commercial/transactional] |
```

Single-keyword clusters are fine - not everything groups.

**A3. Classify intent per cluster**

For each cluster:

| Intent | Signals |
|---|---|
| Informational | how, what, why, guide, tutorial, examples |
| Commercial investigation | best, vs, review, comparison, top, tools |
| Transactional | buy, pricing, hire, service, near me, quote |
| Navigational | brand + product, specific tool name |

**A4. Estimate difficulty**

If competition data is available (keyword difficulty score, top-ranking
domain authority, SERP feature density):

```
For each cluster:
  → Difficulty: Low / Medium / High / Very High
  → Signal: [KD score, or "top 3 are DA 80+ sites", or "featured
    snippet owned by [domain]"]
```

If no competition data: skip this step, note it's unavailable. Don't
guess difficulty.

**A5. Match to existing URLs**

From the site crawl, sitemap, or manual list:

```
For each cluster:
  → Does an existing page target this topic? (title, H1, URL match)
  → If yes: record the URL and current position
  → If no: mark as "no existing page"
```

```
| Cluster | Existing URL | Current position | Status |
|---|---|---|---|
| [topic] | [url] | [pos or "not ranking"] | Mapped |
| [topic] | - | - | Gap - no page |
| [topic] | [url A], [url B] | [pos], [pos] | Cannibalization risk |
```

---

### Part B: Assign and prioritize (reasoning)

**B1. Keyword-to-URL assignment**

For each cluster with an existing URL match:
- Does the page's intent match the cluster's intent? (A product page
  shouldn't target informational keywords)
- Is the page the best match, or would another page be better?
- Are multiple pages competing for this cluster? (cannibalization)

For each cluster with no existing URL:
- Classify as: needs new page, can be absorbed into an existing page's
  scope, or not worth pursuing

Assignment rules:
- **One primary URL per cluster.** Don't split a cluster across pages.
- **Intent must match.** Informational keywords → content pages.
  Transactional keywords → product/service pages.
- **Avoid cannibalization.** If two pages could target the same
  cluster, pick one. Flag the other for differentiation or
  consolidation.

**B2. Prioritize**

Score each cluster on three axes:

```
Priority = MSV × Feasibility × Business value

MSV: raw search volume (from data)
Feasibility: inverse of difficulty + current ranking proximity
  (ranking at pos 15 is more feasible than not ranking at all)
Business value: operator-provided context or inferred from intent
  (transactional > commercial > informational for most businesses)
```

Rank clusters into priority tiers:
- **P1 (immediate):** High MSV + low-medium difficulty + existing
  page that's close to ranking (pos 5-20), or high business value
- **P2 (next quarter):** Medium MSV or medium difficulty, but
  strategically important
- **P3 (backlog):** Low MSV, high difficulty, or low business value
- **Skip:** Not aligned with business, too competitive, navigational
  for another brand

**B3. Produce the gap list**

Clusters marked "no existing page" in A5 that survived prioritization:

```
| Cluster | Total MSV | Intent | Suggested page type | Priority |
|---|---|---|---|---|
| [topic] | [n] | [intent] | [blog post / guide / service page / etc.] | [P1/P2/P3] |
```

This list feeds directly into `content-gap` and `content-brief`.

---

## Output format

**Full mode:**

```
## Keyword Map: [site/section]

**Sources:** [list with date ranges]
**Total keywords:** [n] (cleaned from [n] raw)
**Clusters:** [n]
**Mapped to existing pages:** [n]
**Gaps (no page):** [n]
**Cannibalization risks:** [n]

---

### Keyword mapping table

| Cluster | Primary keyword | MSV | Intent | Assigned URL | Position | Difficulty | Priority |
|---|---|---|---|---|---|---|---|
| [topic] | [keyword] | [n] | [I/C/T] | [url] | [pos] | [L/M/H] | [P1] |

### Supporting keywords per cluster

| Cluster | Supporting keywords | Combined MSV |
|---|---|---|
| [topic] | [kw1], [kw2], [kw3] | [sum] |

### Content gaps

| Cluster | MSV | Intent | Suggested page | Priority |
|---|---|---|---|---|
| [topic] | [n] | [intent] | [page type] | [P1/P2/P3] |

### Cannibalization risks

| Cluster | Competing URLs | Recommendation |
|---|---|---|
| [topic] | [url A], [url B] | [pick winner / differentiate] |

### Recommendations
1. [highest-impact action]
2. [next]
3. [next]
```

**Lite mode:**

```
**Keywords:** [n] | **Clusters:** [n] | **Mapped:** [n] | **Gaps:** [n]

| Cluster | MSV | URL | Position | Priority |
|---|---|---|---|---|
| [topic] | [n] | [url or "GAP"] | [pos or -] | [P1/P2/P3] |
```

No supporting keywords, no cannibalization detail. Expand on request.

## Execution rules
- **Clean and cluster before assigning.** Don't start mapping keywords
  to URLs until clusters are formed.
- **Don't analyze every keyword individually.** Cluster first. 500
  keywords become 30-50 clusters.
- **Don't assign keywords without checking the page.** A URL match by
  title isn't enough - the page's intent must match the cluster's
  intent.
- **One recommendation per cluster.** Don't present multiple URL
  options. Make the call.
- **Offer handoffs.** Gaps feed to `content-gap`. Cannibalization
  risks feed to `cannibalization-audit`. Mapping feeds to
  `content-brief`, `title-meta-optimizer`, and `internal-linking`.

## Rules
- **Never invent search volume.** Every MSV comes from the provided
  data. If no volume data is available, work with keyword count and
  note the limitation.
- **Never invent difficulty scores.** If competition data isn't
  provided, skip difficulty estimation. Don't guess.
- **One primary keyword per URL.** Secondary keywords in the same
  cluster support it, but each URL has one primary target.
- **Intent alignment is mandatory.** Don't assign informational
  keywords to a product page or transactional keywords to a blog
  post. Flag the mismatch.
- **Existing rankings matter.** A page already ranking at position
  12 for a keyword is a better assignment target than a page not
  ranking at all - it's closer to results.
- **Business context overrides raw MSV.** A 500-MSV transactional
  keyword that matches the client's core service outprioritizes a
  5,000-MSV informational keyword with no conversion path.
- **Blueprint wins.** If the team has a keyword mapping format via
  template-learn, follow it.
- **Check style-feedback.md.** Writing preferences apply to any
  narrative output.
