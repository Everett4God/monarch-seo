---
name: local-seo
description: Local SEO audit and optimization - Google Business Profile completeness, NAP consistency, local landing pages, local pack analysis, review strategy, and citation priorities. For businesses with a physical presence.
---

# Local SEO

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Google Business Profile, local pack results, citation and review data.

Audit and optimize local search presence - Google Business Profile,
citations, local landing pages, reviews, and local pack positioning.
For any business that serves customers in a specific geographic area.

## Trigger

- "Audit our local SEO"
- "Optimize our Google Business Profile"
- "Check our NAP consistency"
- "Local SEO analysis for [business/location]"
- "How do we rank in the local pack for [keywords]?"
- "Review our local citations"

## Inputs

**Required:**
- Business name and location(s)
- Target local keywords (e.g., "plumber dallas", "dentist near me")

**Strongly recommended:**
- Google Business Profile data (pasted text, screenshot, or export
  from GBP dashboard)
- Site URL with local landing page(s)
- Citation list or citation audit from BrightLocal/Moz Local/
  Whitespark (CSV or pasted)

**Optional:**
- Competitor GBP profiles (for competitive comparison)
- Review data (Google reviews, Yelp, industry-specific platforms)
- GSC data filtered to local queries
- Rank tracking data for local keywords (with location-specific
  settings)

## Process

### Part A: Audit checklist (mechanical)

**A1. Google Business Profile completeness**

Check each field against GBP best practices. Mark complete, incomplete,
or missing:

```
| Field | Status | Current value | Issue |
|---|---|---|---|
| Business name | [✓/✗] | [value] | [matches legal name? keyword stuffing?] |
| Primary category | [✓/✗] | [value] | [most specific available?] |
| Secondary categories | [✓/✗] | [list] | [all relevant added?] |
| Address | [✓/✗] | [value] | [matches website? consistent format?] |
| Service area | [✓/✗] | [value] | [defined? too broad?] |
| Phone number | [✓/✗] | [value] | [local number? matches website?] |
| Website URL | [✓/✗] | [value] | [points to relevant landing page?] |
| Hours | [✓/✗] | [value] | [complete? special hours set?] |
| Description | [✓/✗] | [value] | [filled? keyword-rich? under 750 chars?] |
| Photos | [✓/✗] | [count] | [cover, logo, interior, exterior, team?] |
| Products/Services | [✓/✗] | [count] | [listed with descriptions?] |
| Attributes | [✓/✗] | [list] | [all applicable set?] |
| Posts | [✓/✗] | [last post date] | [active? frequency?] |
| Q&A | [✓/✗] | [count] | [owner-seeded questions?] |
| Reviews | [info] | [count, avg rating] | [response rate?] |

Completeness score: [n]/15 fields complete
```

**A2. NAP consistency check**

NAP = Name, Address, Phone. Must be identical across all citations.

If citation data is provided, check each source:

```
| Source | Name match? | Address match? | Phone match? | URL match? | Issue |
|---|---|---|---|---|---|
| Website | [✓/✗] | [✓/✗] | [✓/✗] | - | [specific mismatch] |
| GBP | [✓/✗] | [✓/✗] | [✓/✗] | [✓/✗] | [specific mismatch] |
| Yelp | [✓/✗] | [✓/✗] | [✓/✗] | [✓/✗] | [specific mismatch] |
| Facebook | [✓/✗] | [✓/✗] | [✓/✗] | [✓/✗] | [specific mismatch] |
| [other] | [✓/✗] | [✓/✗] | [✓/✗] | [✓/✗] | [specific mismatch] |

Consistency score: [n]/[total] sources fully consistent
Inconsistencies found: [n]
```

Common mismatches: suite/unit number variations, "St" vs "Street",
old phone numbers, former business names.

**A3. Local landing page audit**

For each location-specific page, use page-reader to check:

```
| Element | Present? | Quality |
|---|---|---|
| NAP on page (matches GBP) | [✓/✗] | [plain text, not image?] |
| Embedded Google Map | [✓/✗] | [correct location pinned?] |
| LocalBusiness schema | [✓/✗] | [valid? complete?] |
| Local keywords in title | [✓/✗] | [natural inclusion?] |
| Local keywords in H1 | [✓/✗] | [natural?] |
| Local content (not template) | [✓/✗] | [unique to this location?] |
| Directions / service area text | [✓/✗] | - |
| Local reviews / testimonials | [✓/✗] | - |
| Click-to-call on mobile | [✓/✗] | - |
| Page speed (mobile) | [✓/✗] | [CWV passing?] |
```

If the business has multiple locations using template pages, flag
unique content vs. boilerplate ratio.

**A4. Local pack analysis**

For each target keyword, check the local pack (3-pack) results:

```
| Keyword | In local pack? | Position | Competitors in pack | Features |
|---|---|---|---|---|
| [kw] | [yes/no] | [1/2/3/not shown] | [names] | [ads above? organic below?] |
```

If not in the local pack: is the business eligible? (Has GBP, is in
the service area, category matches the query.)

---

### Part B: Strategic analysis (reasoning)

**B1. Review strategy assessment**

```
**Current state:**
- Google review count: [n]
- Average rating: [n]
- Review response rate: [%] (estimated from visible responses)
- Last review response: [date]
- Competitor average: [n] reviews, [n] rating (if data provided)

**Assessment:**
- Review volume: [ahead / behind / on par] with competitors
- Rating: [competitive / needs improvement]
- Response quality: [personalized / template / absent]

**Recommendations:**
- [specific - "respond to all 23 unresponded reviews, prioritizing
  the 4 negative ones"]
- [specific]
```

**B2. Local content gap analysis**

Compare the business's local content against what competitors have
and what local searchers need:

```
- Location-specific service pages: [has / missing]
- Local blog content: [has / missing]
- Area-specific landing pages: [has / missing]
- FAQ addressing local concerns: [has / missing]
- Local event/community content: [has / missing]
```

**B3. Citation priority recommendations**

If citation data is available:

```
**Missing from key directories:**
| Directory | Category | Priority |
|---|---|---|
| [directory] | [general / industry-specific / local] | [High/Med/Low] |

**Priority order for citation building:**
1. Fix inconsistencies on existing citations first
2. Claim unclaimed listings on major platforms
3. Build new citations on industry-specific directories
4. Build new citations on local/regional directories
```

**B4. Competitive local positioning**

If competitor data is provided:

```
| Factor | You | Competitor A | Competitor B |
|---|---|---|---|
| GBP reviews | [n] | [n] | [n] |
| GBP rating | [n] | [n] | [n] |
| GBP categories | [n] | [n] | [n] |
| Citation count | [n] | [n] | [n] |
| Local pack presence | [%] | [%] | [%] |
```

---

## Output format

**Full mode:**

```
## Local SEO Audit: [business name] - [location]

**Data sources:** [list]

### GBP completeness
[Table from A1]
**Score:** [n]/15

### NAP consistency
[Table from A2]
**Score:** [n]/[total] consistent

### Local landing pages
[Table from A3]

### Local pack position
[Table from A4]

### Reviews
[Assessment from B1]

### Content gaps
[Findings from B2]

### Citations
[Priorities from B3]

### Competitive position
[Comparison from B4 if available]

### Recommendations (prioritized)
1. [action] - [why first] - [effort]
2. [action] - [effort]
3. [action] - [effort]

### Schema recommendation
[LocalBusiness JSON-LD via schema-generator if missing]
```

**Lite mode:**

```
**Business:** [name] | **Location:** [city]
**GBP:** [n]/15 | **NAP:** [n]/[total] consistent | **Reviews:** [n] @ [rating]

| Area | Status | Top action |
|---|---|---|
| GBP | [Complete / Gaps] | [one-line fix] |
| NAP | [Consistent / Issues] | [one-line fix] |
| Landing page | [Good / Needs work] | [one-line fix] |
| Local pack | [In / Out] for [n] keywords | [one-line action] |
| Reviews | [Ahead / Behind] | [one-line action] |
| Citations | [n] missing | [top directory to add] |
```

## Execution rules
- **Start with the GBP checklist.** It's the foundation - everything
  else depends on the profile being complete and accurate.
- **Don't audit what you can't see.** If GBP data isn't provided,
  ask for it. Don't guess at profile completeness.
- **Fix inconsistencies before building new citations.** Wrong NAP
  on 10 existing listings is worse than being absent from 10 new
  directories.
- **Don't list every possible directory.** Focus on the 10-15 that
  matter: Google, Yelp, Facebook, Apple Maps, Bing Places, plus the
  top 5-10 industry-specific directories for this business type.
- **Use page-reader for landing pages.** Don't guess at what's on the
  page - render it and check.
- **Use schema-generator for LocalBusiness schema.** If the page
  is missing LocalBusiness markup, generate it as part of the
  recommendations.

## Rules
- **NAP must be exact.** "123 Main St" and "123 Main Street" are
  inconsistencies. The format used on the website is the canonical
  version. Everything else matches it.
- **Don't keyword-stuff the GBP name.** Google's guidelines prohibit
  adding keywords to the business name. Flag it if the current name
  includes non-name keywords, even if competitors do it.
- **Reviews are earned, not gamed.** Never recommend fake reviews,
  review gating (asking only happy customers), or incentivized
  reviews. These violate platform policies. Recommend legitimate
  review generation: ask all customers, make it easy, respond to
  every review.
- **Local pack ranking factors are not all confirmed.** Proximity,
  relevance, and prominence are confirmed by Google. Everything else
  (review velocity, photo count, post frequency) is Tier 2 or Tier 3
  evidence. Label accordingly.
- **Multi-location businesses need per-location audits.** Don't
  audit one location and apply findings to all. Each location has
  its own GBP, citations, reviews, and competitive landscape.
- **Blueprint wins.** If the team has a local audit template via
  template-learn, follow it instead of the built-in structure.
- **Check style-feedback.md.** Writing preferences apply to all
  narrative sections.
