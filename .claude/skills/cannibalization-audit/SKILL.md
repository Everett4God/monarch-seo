---
name: cannibalization-audit
description: Identify pages competing for the same keywords or delivering the same message. Two-layer detection - structural/verbal similarity (shared words, keywords, headings) and semantic/message similarity (different words, same meaning). Groups cannibalizing pages into clusters with consolidation recommendations.
---

# Cannibalization Audit

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Search Console queries by page, crawl export, keyword map.

Find pages on the same site that compete with each other - either
because they target the same keywords or because they deliver the same
message to the same audience, even when the words are different.

Google's understanding is semantic. Two pages that say the same thing
in different words are duplicates in Google's eyes. This skill catches
both the obvious (same keywords) and the hidden (same message).

## Trigger

- "Are any of our pages cannibalizing each other?"
- "Check for cannibalization on [keyword/topic/page group]"
- "These pages seem to overlap - which one should rank?"
- "Cannibalization audit for [site/section]"
- "Find duplicate or competing pages"

## Inputs

**Required (at least one):**
- Screaming Frog crawl export (best - gives titles, H1s, word count,
  URL structure, internal links for the whole site)
- GSC export (queries + pages - shows which pages Google ranks for
  which queries). Run monthly-report's `gsc-export-parser.py` on it
  first (see `docs/helper-scripts.md`)
- List of URLs to compare (minimum viable input)

**Strongly recommended:**
- GSC query data with page-level breakdown - this is the single best
  signal for cannibalization. When Google ranks different pages for
  the same query across different time periods, that's cannibalization.
- Keyword mapping (which keywords are assigned to which URLs)

**Optional (adds depth):**
- Rank tracking data (SEMrush/Ahrefs - position history per URL per
  keyword, showing URL flipping)
- On-page content (via page-reader or crawl export with body text)
- Internal linking data (which pages link to which)

## Process

The audit runs in two parts. Part A is mechanical pattern matching
that any model can execute efficiently. Part B is semantic reasoning
that runs only on the clusters Part A identifies. This keeps token
use low - deep comparison happens on 10-20 flagged pages, not 200.

---

### Part A: Mechanical detection (pattern matching)

Run these checks in order. Each produces candidate clusters - groups
of 2+ pages that may be cannibalizing.

**A1. GSC query overlap (strongest signal)**

If GSC data is available with page-level breakdown:

```
For each query:
  → How many distinct URLs appeared in results?
  → If 2+ URLs ranked for the same query: flag as candidate cluster

Output:
| Query | URLs ranking | Avg position per URL | Impression split |
|---|---|---|---|
| [query] | [url1], [url2] | [pos1], [pos2] | [imp1], [imp2] |
```

**URL flipping** is the clearest cannibalization signal: Google
alternates which page it ranks for a query. In GSC, this shows as
two URLs with similar impressions for the same query, often with
mediocre positions for both.

**A2. Keyword target overlap**

If a keyword mapping is provided:

```
For each keyword:
  → Is it assigned to more than one URL?
  → Flag as candidate cluster

For each URL:
  → Does it target keywords that overlap with another URL's targets?
  → Flag overlapping pairs
```

**A3. Title and H1 similarity**

From crawl data or page-reader extraction:

```
For each pair of pages in the same site section:
  → Do the titles share 3+ non-stopword terms?
  → Do the H1s share 3+ non-stopword terms?
  → Are the titles or H1s near-identical (>70% word overlap)?
  → Flag matches as candidate cluster

Output:
| URL A | URL B | Title overlap | H1 overlap | Shared terms |
|---|---|---|---|---|
| [url] | [url] | [%] | [%] | [list] |
```

**A4. URL pattern detection**

```
For each URL group sharing a path pattern:
  → /services/X and /solutions/X - different words, same structure?
  → /blog/keyword-A and /blog/keyword-B where A and B are synonyms?
  → /locations/city-A and /locations/city-B with identical templates?
  → Flag structurally suspicious pairs

```

**A5. Thin content clusters**

From crawl data:

```
For pages with similar word counts (within 20%) in the same section:
  → Similar title structure + similar word count = template page risk
  → Flag groups of 3+ pages matching this pattern
```

**Part A output: candidate clusters**

Merge all flagged pairs/groups into deduplicated clusters. Each
cluster is a group of pages that Part A flagged through any check.

```
Candidate clusters: [count]
Total pages involved: [count]
Detection methods that fired:
  - GSC query overlap: [count] clusters
  - Keyword target overlap: [count] clusters
  - Title/H1 similarity: [count] clusters
  - URL pattern: [count] clusters
  - Thin content: [count] clusters
```

If zero candidate clusters: report "No cannibalization signals
detected" with the data sources used and their limitations. Done.

If candidate clusters found: proceed to Part B.

---

### Part B: Semantic analysis (reasoning - per cluster)

For each candidate cluster from Part A, determine whether the pages
actually deliver the same message. This is where model reasoning
matters - different words can carry the same meaning, and the same
words can serve different intents.

**B1. Read the pages**

For each page in the cluster, get the content via page-reader or
crawl export. Extract:
- Primary topic / subject matter
- Target audience (who is this page for?)
- User intent served (informational, commercial, transactional,
  navigational)
- Core message (what does this page tell the reader to believe or do?)
- Unique value (what does this page offer that the others in the
  cluster don't?)

**B2. Compare on two axes**

For each pair of pages in the cluster:

**Structural/verbal similarity:**
- Shared phrases (3+ word sequences appearing in both pages)
- Shared heading structures (similar H2/H3 topics)
- Shared keyword density patterns
- Shared entity mentions
- Rate: **High** (>50% overlap) / **Medium** (25-50%) / **Low** (<25%)

**Semantic/message similarity:**
- Do the pages answer the same question for the same person?
- Do they make the same argument or recommendation, in different words?
- Would a reader who saw both pages feel they got the same information?
- If you merged the unique content from both, would anything be lost?
- Rate: **High** (same message, same audience) / **Medium** (overlapping
  message, overlapping audience) / **Low** (distinct messages or audiences)

**B3. Classify the cannibalization**

```
| Verbal | Semantic | Classification | Action |
|---|---|---|---|
| High | High | Full duplicate | Consolidate or redirect |
| High | Low | Keyword overlap, different intent | Differentiate targeting |
| Low | High | Hidden cannibalization | Consolidate or differentiate messaging |
| Low | Low | False positive - not cannibalizing | Remove from report |
| Medium | Medium | Partial cannibalization | Evaluate which page serves the intent better |
```

**B4. Determine the winner**

For each confirmed cannibalization cluster, identify which page
should be the primary (the one that ranks):

Signals for the winner:
- **More backlinks** (external authority)
- **More internal links pointing to it** (site authority)
- **Better position history** (Google already prefers it)
- **More comprehensive content** (better satisfies intent)
- **Better URL structure** (shorter, cleaner, in the right section)
- **Better engagement metrics** (lower bounce, more time on page - if available)

If signals are split or unclear, present the tradeoff to the operator
and let them decide.

---

## Output format

**Full mode:**

```
## Cannibalization Audit: [site/section]

**Data sources:** [list with date ranges]
**Pages analyzed:** [count]
**Clusters found:** [count] ([count] confirmed, [count] false positives removed)

---

### Cluster [n]: [descriptive name - the shared topic/intent]

**Classification:** [Full duplicate / Hidden cannibalization / Keyword
overlap / Partial cannibalization]
**Detection:** [which Part A checks flagged this]

| URL | Title | Verbal sim. | Semantic sim. | Backlinks | Int. links | Avg. position |
|---|---|---|---|---|---|---|
| [url] ★ | [title] | - | - | [n] | [n] | [n] |
| [url] | [title] | [H/M/L vs ★] | [H/M/L vs ★] | [n] | [n] | [n] |

★ = recommended primary page

**Why these cannibalize:** [2-3 sentences: what the pages share and
why Google would see them as competing. Specific - quote shared
phrases or describe the shared message.]

**Recommendation:**
- **Keep:** [URL] - [why this one wins]
- **Action for others:**
  - [URL]: [consolidate into winner / 301 redirect to winner /
    rewrite to target different intent / noindex / merge specific
    sections into winner then redirect]

**GSC evidence (if available):**
- Query "[query]": [URL A] at position [n], [URL B] at position [n]
- URL flipping detected: [yes/no]

---

[Repeat for each cluster]

---

### Summary

| Cluster | Type | Pages | Recommended action | Priority |
|---|---|---|---|---|
| [name] | [classification] | [n] | [action] | [High/Medium/Low] |

### Implementation order
1. [highest priority action - why first]
2. [next]
3. [next]
```

**Lite mode:**

```
**Clusters:** [count] | **Pages involved:** [count] | **Sources:** [list]

| # | Cluster | Type | Pages | Winner | Action | Priority |
|---|---|---|---|---|---|---|
| 1 | [name] | Hidden cannibal. | [urls] | [url] | Consolidate | High |
| 2 | [name] | Keyword overlap | [urls] | [url] | Differentiate | Medium |
```

Expand details only on request.

## Execution rules
- **Start with Part A.** Don't explain what cannibalization is. Run
  the mechanical checks and report what was found.
- **Don't compare every page to every page.** Use the Part A filters
  to narrow to candidate clusters. Semantic comparison on the full
  site would be a token bonfire.
- **Don't recommend consolidation without reading both pages.** Part A
  flags candidates. Part B confirms. Never recommend a redirect based
  on title similarity alone.
- **Present clusters, not pairs.** If pages A, B, and C all
  cannibalize each other, that's one cluster, not three pairs.
- **One recommendation per cluster.** Don't offer "you could do A or
  B or C." Make the call. If genuinely ambiguous, say why and present
  the tradeoff.

## Rules
- **Never recommend removing content without reading it.** A page
  flagged as a duplicate may serve a different intent that the
  metadata doesn't capture. Always confirm with Part B.
- **Position and CTR rules apply.** Lower position = better. If two
  URLs rank at positions 8 and 12, they're both underperforming vs.
  one URL at position 4. That's the cannibalization cost.
- **Internal links matter.** A page with 50 internal links pointing
  to it is the site's declared preference. A page with 2 internal
  links competing with it is likely an oversight.
- **Redirects are permanent decisions.** When recommending a 301,
  flag the permanence: "This redirect should be permanent. The
  redirected URL loses its individual ranking permanently." Hand off
  to `redirect-mapper` to build the actual redirect map when
  multiple redirects are recommended.
- **Template pages are a special case.** Location pages, product
  pages, and service pages built from templates often trigger
  cannibalization signals because the template text is identical.
  Flag the template issue but evaluate the unique content, not
  the boilerplate.
- **Check style-feedback.md.** Writing preferences apply to the
  narrative sections.
