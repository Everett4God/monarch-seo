---
name: competitor-analysis
description: Full competitive SEO profile of one or more competitors - content strategy, technical health, ranking footprint, strengths, weaknesses, and actionable opportunities for your site. The standalone "tell me everything about this competitor" skill.
---

# Competitor Analysis

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Semrush or Ahrefs domain data, competitor pages through page-reader, crawl data.

Build a complete SEO profile of a competitor: what they do, how they
do it, where they're strong, where they're vulnerable, and what that
means for your strategy.

Content-gap covers keyword overlap. Serp-analysis covers SERP-level
competition. This skill covers the full picture - the competitor as
an organization with an SEO strategy you can read and exploit.

## Trigger

- "Analyze [competitor URL] as a competitor"
- "Tell me everything about [competitor]'s SEO strategy"
- "Competitive analysis for [site] vs [competitor list]"
- "What is [competitor] doing in SEO?"
- "Compare our SEO to [competitor]"

## Inputs

**Required:**
- Competitor URL(s) (at least one domain)

**Strongly recommended:**
- SEMrush or Ahrefs visibility export for the competitor (organic
  keywords, traffic estimates, top pages, backlink summary)
- Your site's data for comparison (same tool export, or GSC data)

**Optional:**
- Screaming Frog crawl of competitor site (deeper technical view)
- Backlink export (Ahrefs/SEMrush - link profile detail)
- Historical visibility data (shows trajectory, not just snapshot)
- Business context ("they're our main competitor in [segment]")

## Process

### Part A: Extract the visible data (mechanical)

**A1. Site structure analysis**

From crawl data, sitemap, or live inspection via page-reader:

```
| Dimension | Finding |
|---|---|
| Domain age | [if available from tool data] |
| URL structure | [flat / hierarchical / mixed - describe the pattern] |
| Main sections | [list top-level paths: /blog/, /services/, /products/, etc.] |
| Estimated page count | [from sitemap or crawl] |
| Content types | [blog posts, guides, tools, landing pages, case studies, etc.] |
| Publishing frequency | [posts per month if visible from blog dates] |
| CMS / platform | [detected from source or tool data] |
```

**A2. Content inventory**

Catalog what they publish and how they structure it:

```
| Section | Page count | Avg word count | Content type | Frequency |
|---|---|---|---|---|
| /blog/ | [n] | [n] | [articles, guides, news] | [n/month] |
| /resources/ | [n] | [n] | [whitepapers, tools, templates] | [n/month] |
| /services/ | [n] | [n] | [service pages] | [static] |
```

**A3. Ranking footprint**

From tool exports (SEMrush/Ahrefs organic keywords report):

```
Total organic keywords: [n]
Estimated organic traffic: [n sessions/month]
Top pages by traffic: [top 10 URLs with estimated traffic]
Keyword distribution:
  - Position 1-3: [n] keywords
  - Position 4-10: [n] keywords
  - Position 11-20: [n] keywords
  - Position 21+: [n] keywords
```

If no tool data: skip. Don't estimate.

**A4. Technical signals**

From page-reader spot checks (3-5 key pages) or crawl data:

```
| Signal | Finding |
|---|---|
| Page speed | [fast / average / slow - from PSI if available] |
| Mobile experience | [responsive / separate mobile / issues] |
| Schema markup | [types used: Article, FAQ, HowTo, Product, etc.] |
| Core Web Vitals | [pass / fail / unknown] |
| HTTPS | [yes / no] |
| Canonical setup | [self-referencing / issues] |
| Internal linking | [dense / sparse - from crawl if available] |
| Indexation signals | [robots.txt, noindex patterns, sitemap quality] |
```

**A5. Backlink profile summary**

From tool exports:

```
| Metric | Value |
|---|---|
| Total backlinks | [n] |
| Referring domains | [n] |
| Domain rating/authority | [score from tool] |
| Top linking domains | [top 5 by authority] |
| Link growth trend | [growing / stable / declining] |
| Anchor text distribution | [branded % / keyword % / generic %] |
```

If no backlink data: skip entirely. Don't estimate.

---

### Part B: Strategic analysis (reasoning)

**B1. Identify content pillars**

From the content inventory and ranking data, determine:
- What are their core topics? (topics they publish about consistently
  and rank well for)
- What is their content strategy? (education-first, product-led,
  SEO-driven, thought-leadership)
- Where do they have topical authority? (topics where they rank for
  many related keywords across multiple pages)

```
Content pillars:
1. [topic] - [n] pages, [n] ranking keywords, [authority level]
2. [topic] - [n] pages, [n] ranking keywords, [authority level]
3. [topic] - [n] pages, [n] ranking keywords, [authority level]
```

**B2. Strengths and weaknesses**

For each dimension (content, technical, links, strategy):

```
**Strengths (what they do well):**
- [specific finding with evidence]
- [specific finding with evidence]

**Weaknesses (where they're vulnerable):**
- [specific finding with evidence]
- [specific finding with evidence]
```

Weaknesses must be specific and evidence-backed, not generic.
"Their blog posts average 600 words while top-ranking competitors
average 1,800" is specific. "Their content could be better" is not.

**B3. Comparative assessment**

If your site data is provided, compare directly:

```
| Dimension | Competitor | Your site | Advantage |
|---|---|---|---|
| Organic keywords | [n] | [n] | [them/you/tied] |
| Estimated traffic | [n] | [n] | [them/you/tied] |
| Domain authority | [n] | [n] | [them/you/tied] |
| Content volume | [n] pages | [n] pages | [them/you/tied] |
| Publishing pace | [n]/month | [n]/month | [them/you/tied] |
| Technical health | [summary] | [summary] | [them/you/tied] |
```

**B4. Opportunities for your site**

Based on the analysis, identify specific opportunities:

```
1. [opportunity] - They rank for [keyword cluster] with [content
   type]. Your site has [stronger/weaker/no] coverage. Action:
   [specific recommendation].

2. [opportunity] - Their [page/section] is [weak because X]. You
   can outcompete by [specific action].

3. [opportunity] - They neglect [topic/format]. This is an
   uncontested space you can own with [action].
```

Opportunities must be actionable. "Write better content" is not an
opportunity. "Their comparison guides lack pricing data - build
comparison pages with real pricing and win the commercial intent
keywords" is.

---

## Output format

**Full mode:**

```
## Competitor Analysis: [competitor domain]

**Data sources:** [list with dates]
**Analysis date:** [date]

---

### Site overview
[A1 table]

### Content strategy
[A2 table + B1 pillars analysis]

### Ranking footprint
[A3 data]

### Technical health
[A4 signals]

### Backlink profile
[A5 summary]

### Strengths
[B2 strengths with evidence]

### Weaknesses
[B2 weaknesses with evidence]

### Head-to-head comparison
[B3 comparison table - if your data was provided]

### Opportunities
[B4 prioritized opportunity list]

### Summary
[3-5 sentences: who this competitor is in SEO terms, what they
do well, where they're vulnerable, and the top 1-2 things your
site should do about it]
```

**Lite mode:**

```
**Competitor:** [domain] | **Keywords:** [n] | **Traffic est.:** [n] | **DR:** [n]

**Pillars:** [topic 1], [topic 2], [topic 3]

| Dimension | Them | You | Edge |
|---|---|---|---|
| [dim] | [val] | [val] | [them/you] |

**Top 3 opportunities:**
1. [one-line]
2. [one-line]
3. [one-line]
```

No detailed strengths/weaknesses, no technical breakdown. Expand on
request.

## Execution rules
- **Extract data before analyzing.** Finish Part A for all data
  sources before starting Part B reasoning.
- **Don't speculate about what you can't see.** If you don't have
  backlink data, don't guess their link strategy. If you don't have
  traffic data, don't estimate it.
- **Don't analyze everything at equal depth.** The operator usually
  cares about content and rankings. Technical and backlinks are
  supporting context unless specifically requested.
- **Focus on actionable differences.** A competitor having more
  backlinks isn't actionable on its own. A competitor ranking for
  keywords you don't target IS actionable.
- **Hand off to specialized skills.** Keyword overlaps → `content-gap`.
  Content format requirements → `content-brief`. SERP competition →
  `serp-analysis`.

## Rules
- **Never invent metrics.** Traffic estimates, keyword counts, and
  authority scores come from tool data only. If no tool data is
  available, work with what page-reader can observe and note the
  limitation.
- **Separate observation from interpretation.** "They publish 12
  blog posts per month" is observation. "They prioritize content
  velocity over depth" is interpretation. Label which is which.
- **Don't assume strategy from tactics.** A competitor publishing
  lots of short posts might be doing it deliberately (news coverage
  strategy) or accidentally (no editorial process). Note what you
  see; flag your interpretation as analysis.
- **Competitor data is a snapshot.** Note the date range of all
  data. Rankings and content change. Caveat recency.
- **Don't compare unfairly.** If the competitor is a Fortune 500 and
  your client is a startup, the comparison should acknowledge the
  resource asymmetry. "They have 2,000 indexed pages" means
  something different for each.
- **Multiple competitors are compared, not blended.** If analyzing
  3 competitors, produce a profile for each. Then a comparative
  summary across all three. Don't average their metrics.
- **Check style-feedback.md.** Writing preferences apply to all
  narrative output.
