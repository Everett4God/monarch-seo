---
name: serp-analysis
description: Analyze what the search results page actually looks like for a keyword - SERP features present, who owns them, realistic click opportunity, and what format your content needs to capture it. Goes beyond "who ranks" to "what does the battlefield look like."
---

# SERP Analysis

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: the live results page (Semrush or Ahrefs SERP data, DataForSEO, or a browser), ranking pages through page-reader.

Analyze the actual search results page for a keyword - not just the
rankings but the full picture: what features are present, who owns
them, where the clicks actually go, and what your content needs to
look like to compete.

Position 1 means nothing if it's below the fold.

## Trigger

- "Analyze the SERP for [keyword]"
- "What does the results page look like for [keyword]?"
- "What SERP features are showing for [keyword set]?"
- "What's the realistic click opportunity for [keyword]?"
- "Can we win the featured snippet for [keyword]?"
- Called by content-brief for competitive landscape research

## Inputs

**Required:**
- Target keyword(s)

**Strongly recommended:**
- GSC data for the keyword (your current position, impressions, CTR). For a
  GSC export, run monthly-report's `gsc-export-parser.py` on it first (see
  `docs/helper-scripts.md`)
- Rank tracking data with SERP feature tracking (SEMrush/Ahrefs -
  shows feature presence over time, not just a snapshot)

**Optional:**
- Competitor URLs to focus on
- Business context ("we're an e-commerce site" changes what features
  matter)
- Historical SERP data (to show feature changes over time)

## Process

### Part A: Map the SERP layout (mechanical)

**A1. Identify SERP features present**

For each target keyword, catalog what appears on the results page.
Use rank tracking tool data if available; otherwise use page-reader
on the live SERP via search.

```
| Feature | Present? | Owner (URL) | Position on page |
|---|---|---|---|
| Ads (top) | [yes/no] | - | [above all organic] |
| Featured snippet | [yes/no] | [url] | [above organic #1] |
| People Also Ask | [yes/no] | - | [position relative to organic] |
| Knowledge panel | [yes/no] | [entity] | [right rail] |
| Local pack | [yes/no] | - | [position] |
| Image carousel | [yes/no] | - | [position] |
| Video results | [yes/no] | [urls] | [position] |
| Shopping results | [yes/no] | - | [position] |
| News/Top stories | [yes/no] | [urls] | [position] |
| Site links | [yes/no] | [url] | [with which result] |
| FAQ rich results | [yes/no] | [urls] | [with which results] |
| How-to rich results | [yes/no] | [url] | [with which result] |
| Ads (bottom) | [yes/no] | - | [below organic] |
```

**A2. Map organic positions with context**

```
| Pos | URL | Title | Type | Above/below fold | Features attached |
|---|---|---|---|---|---|
| 1 | [url] | [title] | [page type] | [above/below] | [sitelinks, FAQ, etc.] |
| 2 | [url] | [title] | [page type] | [above/below] | [features] |
```

"Above/below fold" is estimated from the feature count above it.
If 3+ features appear before organic results, position 1 is likely
below the fold on desktop and definitely below on mobile.

**A3. Estimate click distribution**

Based on features present, estimate where clicks go:

```
Click distribution estimate:
- Ads: [low/medium/high - based on ad presence and commercial intent]
- Featured snippet: [captures ~8-12% of clicks when present]
- Organic #1: [~28% without snippet, ~15-20% with snippet above]
- Organic #2-3: [~15% and ~11% typical, lower with features]
- People Also Ask: [siphons informational clicks]
- Zero-click: [% - searcher gets answer from SERP without clicking]

Realistic organic click opportunity: [assessment]
```

Don't present these percentages as exact measurements. They're
directional estimates based on published CTR studies. Label them
as estimates.

---

### Part B: Strategic analysis (reasoning)

**B1. Feature eligibility assessment**

For each SERP feature present, assess whether your content could
capture it:

```
**Featured snippet:**
- Current owner: [url]
- Format: [paragraph / list / table]
- Your eligibility: [yes - your content answers this / no - wrong
  format / possible - needs restructuring]
- Action: [specific - "add a definition paragraph under the H2
  'What is X'" or "reformat the comparison as a table"]

**People Also Ask:**
- Questions shown: [list the PAA questions]
- Your coverage: [which questions your content already answers]
- Action: [add FAQ schema for covered questions / create content
  for uncovered ones]

**FAQ rich results:**
- Current owners: [urls with FAQ schema]
- Your eligibility: [have FAQ content? have schema?]
- Action: [add FAQ schema / create FAQ section]
```

**B2. Content format requirements**

Based on what's ranking and what features are present:

```
**What the SERP tells you to build:**
- Content type: [the dominant type ranking - guide, comparison,
  tool, etc.]
- Format requirements: [table for snippet, list for PAA, video
  for carousel]
- Minimum depth: [based on ranking content word counts]
- Schema needed: [types that enable rich results on this SERP]
```

**B3. Competitive assessment**

```
**Your position:** [current rank or "not ranking"]
**Realistic target:** [what position is achievable given the
  competition and SERP layout]
**Biggest obstacle:** [the feature or competitor blocking you -
  specific]
**Best opportunity:** [the feature or position most winnable -
  specific]
```

---

## Output format

**Full mode:**

```
## SERP Analysis: [keyword]

**Search volume:** [MSV if available]
**Intent:** [informational / commercial / transactional]
**SERP complexity:** [Low - mostly organic / Medium - 2-3 features /
  High - features dominate the page]

### SERP layout
[Feature map table from A1]

### Organic rankings
[Position table from A2]

### Click opportunity
[Distribution estimate from A3]

### Feature opportunities
[Eligibility assessment per feature from B1]

### What to build
[Content format requirements from B2]

### Competitive position
[Assessment from B3]

### Recommendations
1. [prioritized action]
2. [prioritized action]
3. [prioritized action]
```

**Lite mode:**

```
**Keyword:** [kw] | **Intent:** [type] | **Complexity:** [L/M/H]

**Features:** [list present features]
**Your position:** [rank or "not ranking"]
**Best opportunity:** [one-line]
**Biggest obstacle:** [one-line]

| Action | Target feature | Effort |
|---|---|---|
| [action] | [feature] | [L/M/H] |
```

## Execution rules
- **Map the SERP first.** Don't assess strategy until you know what
  the results page looks like.
- **Don't present CTR estimates as measurements.** They're directional
  based on published studies. Say "approximately" or "typically."
- **Don't analyze every keyword the same way.** If the operator gives
  10 keywords, group by SERP pattern. Five keywords with identical
  feature layouts get one analysis, not five.
- **Focus on actionable features.** Knowledge panels are interesting
  but rarely actionable. Featured snippets and FAQ rich results are
  actionable. Prioritize accordingly.
- **Hand off to content-brief.** When the analysis identifies what
  content format is needed to compete, offer to build the brief via
  `content-brief` with the SERP research as input.

## Rules
- **Never invent ranking data.** Positions come from tool data or
  live observation. If you can't verify a position, say so.
- **Separate observation from interpretation.** "The featured snippet
  shows a paragraph format" is observation. "Your content could
  capture it by adding X" is interpretation. Label which is which.
- **SERP features change.** A snapshot is a snapshot. If historical
  data is available, note feature stability. If not, caveat that
  today's SERP may differ from tomorrow's.
- **Zero-click is real.** For informational queries with featured
  snippets and PAA boxes, a significant percentage of searchers
  never click. Don't ignore this - it affects whether the keyword
  is worth targeting at all.
- **Mobile and desktop SERPs differ.** If the analysis is from a
  desktop view, note that mobile may show different features and
  a more compressed layout. Flag when this matters.
- **Check style-feedback.md.** Writing preferences apply to
  narrative sections.
