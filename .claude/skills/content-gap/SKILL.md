---
name: content-gap
description: Turn a SEMrush/Ahrefs content gap export into actionable recommendations. Groups missing keywords by intent and topic, matches against existing pages, reads competitor content to identify what they do differently, and classifies each gap as new page needed, existing page expansion, intent mismatch, or not worth pursuing.
---

# Content Gap Analysis

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Semrush or Ahrefs content gap export, the site's pages and keyword map.

Take a tool export that says "you don't rank for these keywords" and
turn it into a plan that says "here's what to do about each one and
why."

SEMrush and Ahrefs show the gap. This skill diagnoses the cause and
prescribes the fix.

## Trigger

- "Here's a content gap export - what should we do?"
- "What content are we missing compared to [competitor]?"
- "Content gap analysis for [site] vs [competitors]"
- "Where are the keyword opportunities we're not covering?"

## Inputs

**Required:**
- Content gap export from SEMrush, Ahrefs, or similar tool (CSV,
  XLSX, pasted table). Expected columns: keyword, search volume,
  competitor URL(s), competitor position(s), your position (or blank
  if not ranking).

**Strongly recommended:**
- Screaming Frog crawl export or sitemap of your site - needed to
  match gaps against existing pages
- GSC export - shows what your pages actually rank for vs. what the
  tool reports. Run monthly-report's `gsc-export-parser.py` on it
  first (see `docs/helper-scripts.md`)

**Optional:**
- Keyword mapping (which keywords → which URLs on your site)
- Content briefs or topic clusters already in development
- Business priority context ("we care about [product category] more
  than [service category]")

## Process

### Part A: Classify and group the gaps (mechanical)

**A1. Clean and deduplicate the export**

Tool exports are noisy. Before analysis:
- Remove keywords with zero or very low search volume (operator sets
  the threshold - default: exclude <10 MSV unless high commercial
  intent)
- Remove branded competitor terms (you can't rank for their brand)
- Remove keywords you already rank for in positions 1-10 (not a gap
  - you're already there, unless position is declining)
- Deduplicate near-identical keywords ("seo audit" / "seo audits" /
  "seo site audit") - group them, keep the highest-volume variant
  as the representative, sum the group volume
- Note how many keywords were in the raw export vs. after cleaning

```
Raw export: [n] keywords
After cleaning: [n] keywords ([n] removed: [n] low volume,
[n] branded, [n] already ranking, [n] deduplicated)
```

**A2. Group by topic**

Cluster the remaining keywords into topic groups based on:
- Shared root terms (all keywords containing "technical seo")
- Shared intent (all keywords asking "how to [X]")
- Shared competitor page (keywords where the same competitor URL
  ranks - that page covers a topic you don't have)

Each topic group becomes a gap to analyze. Single-keyword groups
are fine - not everything clusters.

```
| Topic group | Keywords | Total MSV | Top keyword | Competitor page(s) |
|---|---|---|---|---|
| [topic] | [n] | [sum] | [highest vol keyword] | [url(s)] |
```

**A3. Classify intent per group**

For each topic group, classify the dominant search intent:

```
| Intent | Signal | Example |
|---|---|---|
| Informational | how, what, why, guide, tutorial | "how to do a technical seo audit" |
| Commercial investigation | best, vs, review, comparison, top | "best seo audit tools" |
| Transactional | buy, pricing, hire, service, near me | "seo audit services" |
| Navigational | brand + product, specific tool name | "screaming frog seo spider" |
```

Navigational intent for someone else's brand = not actionable. Flag
and skip.

**A4. Match against existing pages**

For each topic group, check if your site already has a page that
*should* cover this topic:

```
For each topic group:
  → Search your crawl export / sitemap for pages with matching
    title, H1, URL path, or keyword targets
  → If match found: this is a "coverage exists but underperforms" gap
  → If no match: this is a "no coverage" gap
```

```
| Topic group | Your page | Status |
|---|---|---|
| [topic] | [url] | Exists - position [n] or not ranking |
| [topic] | none | No coverage |
| [topic] | [url] | Exists - wrong intent (page is [X], query is [Y]) |
```

**Part A output:**

```
Topic groups: [n]
  - No coverage (need new page): [n]
  - Underperforming (page exists): [n]
  - Intent mismatch (wrong page type): [n]
  - Not actionable (branded/nav): [n]

Total opportunity: [sum MSV of actionable groups]
```

If zero actionable groups: report with data sources and limitations.
Done.

---

### Part B: Diagnose the gaps (reasoning - per topic group)

For each actionable topic group, determine *why* the gap exists and
*what to do about it*. This requires reading competitor content and
(when available) your existing content.

**B1. Read competitor pages**

For the top 1-2 competitor URLs ranking for each topic group, use
page-reader to extract:
- Content type (blog post, service page, tool page, guide, landing
  page, comparison page, resource hub)
- Content depth (word count, number of sections, detail level)
- Content structure (H2/H3 outline - what subtopics do they cover?)
- Unique elements (calculator, interactive tool, data table,
  downloadable resource, video, original research)
- Internal linking (do they link to related content extensively?)
- Schema markup (FAQ, HowTo, Article - rich result eligibility)

Don't describe the page design. Extract what makes it rank.

**B2. Read your page (if one exists)**

If your site has a page for this topic, read it the same way and
compare:
- What does the competitor cover that you don't?
- What do you cover that they don't? (your advantages)
- Is the content type the same? (their guide vs. your product page =
  intent mismatch, not content depth issue)
- Is the content depth comparable?
- Do they have structural advantages (better schema, better internal
  linking, interactive elements)?

**B3. Diagnose and prescribe**

For each topic group, classify the gap and write the recommendation:

```
**Gap type: New page needed**
When: No existing page covers this topic.
Recommendation: Create [content type] targeting [keywords].
  Include: [subtopics the competitors cover]
  Differentiate with: [angle or depth not in competitor content]
  Estimated effort: [Low - short post / Medium - full guide /
  High - research piece or tool]

**Gap type: Existing page - content depth**
When: Your page exists but is thinner than competitors.
Recommendation: Expand [URL] to cover [missing subtopics].
  Add: [specific sections/content the competitors have]
  Current word count: [n] → Target: [n] (based on competitor avg)
  Estimated effort: [Low/Medium/High]

**Gap type: Existing page - intent mismatch**
When: Your page exists but serves a different intent than the query.
Recommendation: Either rewrite [URL] to match [intent], or create
  a new [content type] for the [intent] and keep [URL] for its
  current purpose.
  Competitor serves: [intent] with [content type]
  Your page serves: [intent] with [content type]
  Estimated effort: [Medium/High]

**Gap type: Existing page - structural disadvantage**
When: Content depth is comparable but competitors have advantages
in schema, internal linking, media, or interactive elements.
Recommendation: Add [specific structural elements] to [URL].
  Competitor has: [elements]
  Your page has: [elements]
  Estimated effort: [Low/Medium]

**Gap type: Not worth pursuing**
When: The gap exists but the opportunity cost isn't justified.
Reasons: too low volume, too competitive (top 3 are massive
authority sites), outside your topical authority, requires content
type you can't produce (original research, proprietary data).
Recommendation: Skip. Revisit in [timeframe] if [condition].
```

---

## Output format

**Full mode:**

```
## Content Gap Analysis: [your site] vs [competitors]

**Data source:** [tool] export ([date])
**Raw keywords:** [n] → After cleaning: [n]
**Topic groups:** [n] actionable ([n] total)
**Total opportunity:** [sum MSV]

---

### Priority 1: [topic group name] - [total MSV]

**Gap type:** [classification]
**Keywords:** [top 3-5 by volume, each with MSV]
**Intent:** [informational / commercial / transactional]
**Your page:** [URL or "none"]
**Competitor page:** [URL] (position [n])

**What the competitor does:**
[3-5 bullets: content type, depth, structure, unique elements]

**What you're missing:**
[Specific - not "better content" but "a comparison table of the
top 5 tools with pricing, which their page has in section 3"]

**Recommendation:**
[Specific action with estimated effort]

**Quick win?** [yes - can be done this week / no - needs planning]

---

### Priority 2: ...

---

## Summary

| Priority | Topic | MSV | Gap type | Action | Effort | Quick win |
|---|---|---|---|---|---|---|
| 1 | [topic] | [n] | [type] | [action] | [L/M/H] | [yes/no] |

## Not pursued ([n] groups)
| Topic | MSV | Reason skipped |
|---|---|---|
| [topic] | [n] | [reason] |
```

**Lite mode:**

```
**Source:** [tool] ([date]) | **Gaps:** [n] actionable | **MSV:** [total]

| # | Topic | MSV | Gap type | Your page | Action | Effort |
|---|---|---|---|---|---|---|
| 1 | [topic] | [n] | New page | - | Create [type] | Med |
| 2 | [topic] | [n] | Thin content | [url] | Expand: [what] | Low |
```

No competitor analysis detail. Expand on request.

## Execution rules
- **Start with Part A.** Don't read competitor pages until you know
  which gaps are worth investigating.
- **Don't analyze every keyword individually.** Group first, then
  analyze per group. 200 keywords become 15-20 topic groups.
- **Don't read every competitor page.** Read the top 1-2 per topic
  group. If 5 competitors rank, pick the top-positioning one and
  one from a site similar in authority to yours.
- **Prioritize by MSV × feasibility.** A 10K MSV gap where you need
  original research is lower priority than a 2K MSV gap where you
  just need to add two sections to an existing page.
- **Don't recommend "create better content."** That's not actionable.
  Say what specifically to create, what to include, and what
  differentiates it.
- **One recommendation per gap.** Not "you could do A or B." Make
  the call.
- **Offer to build the brief.** For every "new page needed" gap,
  offer to hand off to `content-brief` to build the writer-ready
  brief from the research you just did.

## Rules
- **Never invent search volume.** Every MSV comes from the tool
  export. If the export doesn't include volume, say so and work
  with keyword count instead.
- **Branded keywords are not gaps.** You can't rank for a
  competitor's brand. Flag and skip.
- **Existing rankings are not gaps.** Position 1-10 for a keyword
  is not a gap unless the operator specifically asks about improving
  page-1 rankings.
- **Intent matters more than keywords.** A keyword gap where the
  intent doesn't match your business is not an opportunity. "Best
  free SEO tools" is not actionable for an enterprise SEO agency.
  Flag these as "not aligned with business model."
- **Quick wins first.** Expanding an existing page is almost always
  faster and more effective than creating a new one. Prioritize
  "existing page needs depth" over "new page needed" when both
  have similar MSV.
- **Check style-feedback.md.** Writing preferences apply to all
  narrative output.
