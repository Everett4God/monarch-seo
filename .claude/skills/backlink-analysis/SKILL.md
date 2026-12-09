---
name: backlink-analysis
description: Analyze a site's backlink profile from Ahrefs/SEMrush/Majestic exports. Classifies links, flags toxic patterns, identifies strongest assets and link building opportunities, compares against competitors. Outputs a health assessment with prioritized actions.
---

# Backlink Analysis

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Ahrefs or Semrush backlinks (MCP, API or export), Majestic export.

Take a backlink export and turn it into an actionable profile
assessment - health, risks, assets, and opportunities. Not a data
dump, but a diagnosis with specific next steps.

## Trigger

- "Analyze our backlink profile"
- "Here's our Ahrefs export - what's our link health?"
- "Find link building opportunities from this data"
- "Check for toxic backlinks"
- "Compare our backlinks to [competitor]"
- "Should we disavow anything?"

## Inputs

**Required:**
- Backlink export from Ahrefs, SEMrush, or Majestic (CSV, XLSX,
  or pasted table). Expected columns vary by tool but typically:
  referring URL, referring domain, target URL, anchor text,
  link type (follow/nofollow), domain rating/authority, first seen,
  last seen.

**Strongly recommended:**
- Competitor backlink exports (for gap analysis)
- Current disavow file (if one exists - to check coverage)
- Site crawl or sitemap (to match backlinks to live pages)

**Optional:**
- Historical backlink data (for velocity analysis)
- Anchor text distribution from the tool
- Lost/new backlink reports (for recent changes)

## Process

### Part A: Profile inventory (mechanical)

**A1. Clean and validate the import**

```
Raw links: [n]
After dedup: [n] ([n] duplicate URLs removed)
Unique referring domains: [n]
```

Remove exact duplicate rows. Flag if the export is truncated
(many tools cap at 100K rows). Note the export date - backlink
data ages fast.

**A2. Classify link types**

```
| Type | Count | % of total |
|---|---|---|
| Dofollow | [n] | [%] |
| Nofollow | [n] | [%] |
| UGC | [n] | [%] |
| Sponsored | [n] | [%] |
| Redirect (3xx) | [n] | [%] |
```

A healthy profile is majority dofollow with a natural mix of
nofollow. A profile that is 95%+ dofollow or has an unusual
proportion of sponsored/UGC may signal manipulation.

**A3. Categorize by domain authority tier**

Group referring domains into tiers based on domain rating (DR)
or domain authority (DA), depending on the tool:

```
| Tier | DR/DA range | Domains | Links | % of links |
|---|---|---|---|---|
| Elite | 80+ | [n] | [n] | [%] |
| Strong | 50-79 | [n] | [n] | [%] |
| Moderate | 20-49 | [n] | [n] | [%] |
| Low | 1-19 | [n] | [n] | [%] |
| Unknown/0 | 0 | [n] | [n] | [%] |
```

**A4. Anchor text distribution**

```
| Category | Count | % |
|---|---|---|
| Branded (company/site name) | [n] | [%] |
| URL/naked link | [n] | [%] |
| Exact match keyword | [n] | [%] |
| Partial match keyword | [n] | [%] |
| Generic ("click here", "read more") | [n] | [%] |
| Image (empty anchor) | [n] | [%] |
| Other | [n] | [%] |
```

Natural distribution: branded + URL anchors should be the majority
(50-70%+). Exact match keywords above 5-10% may signal manipulation.
Flag if exact match is disproportionate.

**A5. Flag potentially toxic links**

Scan for these patterns - each is a signal, not proof. Multiple
signals on the same domain increase confidence:

```
Toxic signals:
- Domain has DR/DA 0-5 AND no organic traffic → spam site
- Referring page has 50+ outbound links → link farm pattern
- Anchor text is exact match keyword from a low-quality domain
- Domain name is keyword-stuffed or gibberish
- Link appeared in a burst (10+ links from same domain in one day)
- Domain is in a known spam TLD cluster (.xyz, .top, .info farms)
- Referring page content is in a different language with no context

Flag each with the specific signals detected:
| Referring domain | DR | Signals | Confidence | Recommendation |
|---|---|---|---|---|
| [domain] | [n] | [list signals] | [High/Medium/Low] | [disavow / investigate / ignore] |
```

**A6. Link velocity**

If historical data or first-seen dates are available:

```
| Period | New links | Lost links | Net | Avg DR of new |
|---|---|---|---|---|
| [month] | [n] | [n] | [+/-] | [n] |
```

Sudden spikes or drops are notable. A spike in low-quality links
may indicate a negative SEO attack or a spam wave.

---

### Part B: Strategic analysis (reasoning)

**B1. Profile health assessment**

Synthesize Part A into an overall assessment:

```
**Profile health:** [Strong / Moderate / Weak / At risk]

**Strengths:**
- [specific - "12 links from DR 80+ news sites, all editorial"]
- [specific]

**Concerns:**
- [specific - "anchor text is 22% exact match 'best seo tools',
  well above natural range"]
- [specific]

**Comparison to typical profile in [industry]:**
[One paragraph: how does this profile compare to what you'd expect
 for a site of this size/type in this industry?]
```

**B2. Strongest link assets**

Identify the most valuable backlinks - these are worth protecting:

```
| Referring domain | DR | Link type | Why valuable |
|---|---|---|---|
| [domain] | [n] | [editorial/resource/etc.] | [reason] |
```

Top 10-15 by value. Value = DR × relevance × editorial nature.
A DR 60 link from a topically relevant site is worth more than a
DR 90 link from a generic directory.

**B3. Link building opportunities**

If competitor data is provided:

```
**Competitor gap - domains linking to them but not you:**
| Domain | DR | Links to competitor | Opportunity type |
|---|---|---|---|
| [domain] | [n] | [n] | [guest post / resource page / broken link / mention] |

Prioritize by: DR × topical relevance × feasibility
```

If no competitor data:

```
**Opportunities from your existing profile:**
- Domains linking to you once → pitch additional content
- Unlinked brand mentions → request link (if discoverable from data)
- Broken backlinks (linking to your 404 pages) → redirect or reclaim
- Pages with high backlinks but low traffic → content may need refresh
```

**B4. Disavow recommendation**

```
**Disavow action:**
- **High confidence toxic (disavow):** [n] domains - [specific pattern]
- **Investigate first:** [n] domains - signals present but not conclusive
- **Ignore:** [n] flagged domains - low risk, not worth the effort
- **Already in disavow file:** [n] domains (if disavow provided)

**Total recommended disavow additions:** [n] domains
```

---

## Output format

**Full mode:**

```
## Backlink Profile Analysis: [site]

**Data source:** [tool] export ([date])
**Total backlinks:** [n] | **Referring domains:** [n]
**Profile health:** [Strong / Moderate / Weak / At risk]

### Profile overview
[Type distribution table from A2]
[Authority tier table from A3]

### Anchor text distribution
[Table from A4]
[Assessment: natural or concerning, with specific numbers]

### Link velocity
[Table from A6 if available]

### Strongest assets
[Top links table from B2]

### Toxic link flags
[Table from A5]
**Disavow recommendation:** [summary from B4]

### Opportunities
[Prioritized list from B3]

### Recommendations
1. [prioritized action]
2. [next]
3. [next]
```

**Lite mode:**

```
**Site:** [site] | **Source:** [tool] ([date])
**Links:** [n] | **Domains:** [n] | **Health:** [rating]

| Metric | Value | Status |
|---|---|---|
| Dofollow % | [%] | [OK / Flag] |
| Avg DR | [n] | [OK / Low] |
| Exact match anchor % | [%] | [OK / High] |
| Toxic flags | [n] domains | [action needed / clean] |

**Top opportunity:** [one-line]
**Top risk:** [one-line]
```

## Execution rules
- **Start with the inventory.** Don't assess health until you have
  the full picture from Part A.
- **Don't flag every low-DA link as toxic.** Low authority alone is
  not toxic. It needs additional signals - link farm pattern, keyword
  spam, burst acquisition. A DR 5 local business directory is
  legitimate.
- **Don't recommend mass disavow.** Be surgical. Each disavow
  recommendation needs specific evidence. "These 15 domains show
  PBN patterns: identical templates, keyword-stuffed anchors, and
  burst acquisition" - not "these 200 domains have low DA."
- **Competitor gap is actionable only with feasible paths.** Don't
  list 500 competitor domains. Focus on the 10-20 where you can
  realistically earn a link (resource pages, guest post
  opportunities, broken links, relevant directories).

## Rules
- **Never invent backlink data.** Every number comes from the export.
  If a metric wasn't in the export, say so.
- **DR/DA is a tool metric, not Google's.** Always caveat: "Domain
  rating is [tool]'s proprietary metric, not a Google ranking factor.
  It's used here as an authority proxy."
- **Disavow is a last resort.** Google's guidance is clear: ignore
  most spammy links. Only disavow when there's clear evidence of
  manipulation (a manual action, a pattern of purchased links, or
  a negative SEO attack with volume). Flag the Google guidance when
  recommending disavow.
- **Link velocity context matters.** A spike from a viral article is
  not the same as a spike from purchased links. Check the referring
  pages before diagnosing.
- **Nofollow links have value.** They don't pass PageRank but drive
  referral traffic and diversify the profile. Don't dismiss them.
- **Check style-feedback.md.** Writing preferences apply to narrative
  sections.
