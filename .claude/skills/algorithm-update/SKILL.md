---
name: algorithm-update
description: Structured analysis document for a specific Google algorithm update. Separates confirmed facts from industry speculation from your own analysis. Produces a reference document for clients, team, or future comparison - not a news summary.
---

# Algorithm Update Analysis

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: official Google announcements, Search Status Dashboard, ranking data from Search Console, Semrush or Ahrefs.

Produce a full investigation and response document for a specific
Google algorithm update. This is the reference document your team
reads when a client asks "what happened to our traffic" - not a
news slide, but the deep analysis.

seo-news-brief covers "what happened this week." This skill covers
"what does this specific update mean for us and what do we do."

## Trigger

- "Google just rolled out [update name] - analyze it"
- "Our traffic dropped after the [update] - what happened?"
- "Write up an analysis of the [month/year] core update"
- "Client is asking about the [update] - build the response doc"
- "What do we know about the latest algorithm update?"

## Inputs

**Required:**
- Update identification (name, approximate dates, or "the update
  that just rolled out")

**Strongly recommended:**
- Traffic data before and after (GA4 export or verbal summary)
- Ranking data before and after (GSC, SEMrush, Ahrefs)
- Official Google statements (links or pasted text)

**Optional:**
- Industry analysis articles (operator provides - the skill doesn't
  search for speculation)
- Competitor traffic/ranking changes (from visibility tools)
- Site-specific context ("we just did a migration" / "we published
  50 new pages last month")

## Process

### 1. Establish the timeline

```
**Update:** [official name or description]
**Type:** [core / spam / helpful content / link / product reviews /
  page experience / other / unconfirmed]
**Announced:** [date, source] or "not officially announced"
**Rollout started:** [date, source]
**Rollout completed:** [date, source] or "still rolling out"
**Previous update of this type:** [name, date - for comparison]
```

If the update hasn't been officially confirmed by Google, say so
plainly. Don't treat industry speculation as confirmation.

### 2. Catalog what's known - by evidence tier

Separate every piece of information into tiers:

**Tier 1 - Confirmed (official Google source):**
- [fact] - Source: [Google blog post / Search Central doc / 
  Danny Sullivan tweet / Google SearchLiaison], [date]
- [fact] - Source: [source], [date]

**Tier 2 - Observed (data-backed):**
- [observation] - Source: [your data / named tool data / named
  third-party study], [date]
- [observation] - Source: [source], [date]

**Tier 3 - Reported (industry sources):**
- [claim] - Source: [publication/person], [date]
  Corroboration: [supported by your data? / contradicted? / untested?]

**Tier 4 - Analysis (your assessment):**
- [interpretation] - Based on: [which Tier 1-3 items support this]
- [interpretation] - Based on: [evidence]

Every claim in the document is tagged with its tier. No untagged
assertions.

### 3. Assess the impact

**A. Industry-wide patterns**

If third-party data or industry reports are available:
```
**Observed patterns:**
- [pattern] - [evidence tier tag] - [source]
- Sites that [characteristic] appear to have [gained/lost] - [tier]
- Sites that [characteristic] appear to have [gained/lost] - [tier]

**Sectors affected:**
- [sector]: [impact direction and magnitude] - [tier]
```

If limited data: say "insufficient data to assess industry-wide
patterns" rather than speculating.

**B. Your site / client impact**

If traffic and ranking data is provided:
```
**Traffic impact:**
| Metric | Pre-update ([dates]) | Post-update ([dates]) | Change |
|---|---|---|---|
| Organic sessions | [n] | [n] | [+/- %] |
| Organic users | [n] | [n] | [+/- %] |
| [key landing page group] | [n] | [n] | [+/- %] |

**Comparison window:** [dates] - [why this window was chosen,
  e.g. "2 weeks before vs. 2 weeks after rollout start"]

**Ranking impact:**
| Keyword group | Avg position before | Avg position after | Change |
|---|---|---|---|
| [group] | [n] | [n] | [+/- n] |

**Pages most affected:**
| URL | Traffic before | Traffic after | Change | Likely reason |
|---|---|---|---|---|
| [url] | [n] | [n] | [%] | [Tier 4 - reason] |

**Correlation with update:** [strong - timing matches exactly /
  moderate - timing overlaps but other factors present /
  weak - changes may be unrelated. Explain.]
```

If no traffic data provided: skip this section entirely. Don't
estimate impact without data.

### 4. Determine the response

**A. No action needed when:**
- Traffic/rankings stable or improved
- Changes are within normal fluctuation range
- Site already follows the practices the update targets

If no action needed, say so explicitly with the evidence. Clients
need reassurance backed by data, not just "you're fine."

```
**Assessment:** No action needed.
**Evidence:** [specific - "organic traffic +3% in the two weeks
  post-update, within normal weekly fluctuation range of ±5%.
  No ranking losses on target keywords."]
**Monitoring plan:** [what to watch and for how long]
```

**B. Action needed when:**
- Measurable traffic or ranking losses correlated with update timing
- Site characteristics match observed penalty patterns

```
**Assessment:** Action recommended.
**Affected areas:** [specific pages, sections, or content types]
**Root cause hypothesis:** [Tier 4 - based on which evidence]

**Recommended actions:**
1. [action] - [what specifically to do, which pages, expected impact]
   Priority: [High/Medium/Low]
   Timeline: [immediate / this week / this month / monitor first]
2. [action] - [details]
3. [action] - [details]

**What NOT to do:**
- [common overreaction to avoid - e.g. "don't mass-delete content
  without evaluating it individually"]
- [knee-jerk response that could make things worse]
```

**C. Wait and monitor when:**
- Update still rolling out
- Insufficient data to assess
- Changes are small and may stabilize

```
**Assessment:** Monitor - insufficient data for action.
**Reason:** [specific - "update still rolling out, data covers
  only 3 days"]
**Check back:** [date - when enough data exists to assess]
**Metrics to watch:** [specific metrics with thresholds -
  "if organic sessions drop >10% week-over-week for 2 consecutive
  weeks, escalate"]
```

### 5. Future reference section

```
**What this update targeted (summary):**
[2-3 sentences - what the update rewarded or penalized, based on
 all available evidence with tier tags]

**Comparison to previous updates:**
- [Previous update name]: [how this one differs or continues the
  pattern]

**Lessons for content strategy:**
- [takeaway that applies beyond this specific update]

**Next expected update of this type:** [if a pattern exists -
  e.g. "core updates have been roughly quarterly in 2026"]
```

## Output format

**Full mode:** The complete analysis document as structured above
(sections 1-5). This is a reference document - built to be shared,
re-read, and compared against future updates.

**Lite mode:**

```
**Update:** [name] | **Type:** [type] | **Dates:** [start-end]
**Status:** [rolling out / complete]

**Confirmed (Tier 1):**
- [fact] - [source]

**Observed (Tier 2):**
- [observation] - [source]

**Your impact:** [one-line summary with key metric]
**Assessment:** [no action / action needed / monitor]
**Top action:** [one-line, or "none - monitoring"]
```

No industry analysis, no comparison to previous updates, no
detailed action plan. Expand on request.

## Execution rules
- **Start with the timeline.** Establish what update, when, and
  what Google said before analyzing anything.
- **Don't search for speculation.** Use what the operator provides
  plus official Google sources. If the operator wants industry
  analysis included, they provide the articles.
- **Don't rush to prescribe.** If the update is still rolling out
  or data is thin, the right answer is "monitor." Say so confidently.
- **Don't conflate correlation with causation.** Traffic dropped
  after an update ≠ traffic dropped because of the update. Other
  factors (seasonality, site changes, competitor actions) must be
  considered.

## Rules
- **Evidence tiers are non-negotiable.** Every claim is tagged.
  Untagged assertions don't appear in the document.
- **Never present speculation as fact.** "Industry sources suggest"
  is not "Google confirmed." The tier system exists to prevent this.
- **Official sources first.** Google's own statements always come
  before third-party analysis. When they conflict, note the conflict.
- **Data windows matter.** Comparing the wrong time periods produces
  wrong conclusions. State the comparison window explicitly and
  justify why it was chosen.
- **Don't recommend panic actions.** Mass content deletion, disavow
  files, drastic site restructuring - these are rarely the right
  response to an algorithm update. If recommending a major action,
  flag the risk explicitly.
- **Updates settle.** Initial rankings after an update often shift
  as the rollout completes. Note when analysis is based on
  incomplete rollout data.
- **Blueprint wins.** If the team has an update analysis template
  via template-learn, follow it instead of the built-in structure.
- **Check style-feedback.md.** Writing preferences apply to all
  narrative sections.
- **Run the delivery check.** After drafting, run the delivery check in CLAUDE.md
  (Bulletproof triage on the tier classifications, an Unslopify pass on the narrative, the
  script check, and the check block) before delivery. Offer the full
  `bulletproof` gauntlet on any claim the triage marks CONDITIONAL.
