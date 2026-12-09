---
name: seo-report
description: Ad-hoc SEO performance narrative from raw data - no blueprint required. Operator provides numbers, gets a structured analysis back. For one-off reports, QBRs, stakeholder updates, or any performance story outside the monthly report cycle.
---

# SEO Report

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: whatever the operator provides, plus Search Console, GA4, Semrush or Ahrefs when connected.

## When to use

When the operator needs a performance narrative from raw data and it's
NOT the monthly report cycle. This is the ad-hoc counterpart to
`monthly-report` - no blueprint required, no recurring schedule.

- "Here are the numbers - write up the performance story"
- "Put together a report from this data"
- "I need a QBR deck from these metrics"
- "Summarize this quarter's SEO performance"
- "Write up a report for [stakeholder] from this data"
- Any time raw numbers need to become a structured narrative

**Use monthly-report instead** when: building the regular recurring
report from a blueprint. **Use this skill** when: the data doesn't fit
the monthly blueprint, it's a one-off, or no blueprint exists yet.

## Inputs

**Required:**
- Raw performance data (any combination of the below)

**Accepted data formats:**
- Pasted numbers or tables
- CSV/XLSX uploads (GSC exports, GA4 exports, rank tracking exports)
- Screenshots of dashboards
- Google Sheets links
- Verbal summary ("traffic was up 15%, conversions flat, we lost
  rankings on these 5 terms")

**Common data types (use whatever's available):**

| Data type | What it feeds | Source |
|---|---|---|
| Organic traffic (sessions/users) | Traffic narrative | GA4 |
| Keyword rankings + position changes | Rankings narrative | GSC, SEMrush, Ahrefs |
| Click/impression/CTR/position | Search performance | GSC |
| Conversions/goals from organic | Business impact | GA4 |
| Backlink data | Authority narrative | Ahrefs, SEMrush, Majestic |
| Core Web Vitals | Technical health | PSI, CrUX, GSC |
| Competitor rankings | Competitive context | SEMrush, Ahrefs |
| Content published/updated | Activity context | CMS, operator |
| Technical changes made | Activity context | Operator |

The operator provides whatever they have. The skill works with
incomplete data - it just notes what's missing.

## Process

### 1. Identify what data is provided

Scan the input. For each data type above, mark:
- **Provided:** [data type] - [date range] - [source]
- **Not provided:** [data type]

Don't ask for missing data unless the operator said "full report" or
"comprehensive." Work with what's here.

### 2. Identify the audience and purpose

If not stated, ask once: "Who's reading this and what decision does
it support?" This determines:
- **Executive/stakeholder:** Lead with business metrics (traffic,
  conversions, revenue impact). Technical details in appendix or
  omitted.
- **SEO team/peer:** Lead with rankings, technical findings, tactical
  recommendations. Full detail.
- **Client (agency context):** Lead with outcomes tied to their KPIs.
  Frame work done as progress toward objectives.

If the operator says "just write it up" without specifying audience,
default to client-facing format.

### 3. Check for a blueprint

Before writing, check:
1. Does a blueprint exist for this report type? (`blueprint-seo-report.md`,
   `blueprint-qbr.md`, `blueprint-performance-review.md`)
2. If yes: follow the blueprint's structure, voice, and formatting.
3. If no: use the built-in structure below.

### 4. Build the narrative

**Structure (built-in - blueprint overrides this):**

```
## [Report title - descriptive, not generic]

**Period:** [date range]
**Data sources:** [list each source and date range]

### Executive summary
[2-3 sentences: what happened, what it means, what's next.
 Lead with the biggest finding. No fluff.]

### Performance overview
[The core metrics in a comparison table:]

| Metric | Current period | Prior period | Change | Direction |
|---|---|---|---|---|
| [metric] | [value] | [value] | [+/- value or %] | [↑ improved / ↓ declined / → flat] |

### [Section per data theme - name after the content, not "Section 1"]

[For each theme: what the data shows → why it matters → what to do.
 Each theme gets one section. Typical themes:]
- Rankings & visibility
- Traffic & engagement
- Conversions & business impact
- Technical health
- Competitive landscape
- Content performance

[Only include sections where data was provided. Don't create empty
 sections or sections that say "no data available."]

### Key wins
[Bullet list: what went well, with numbers. Keep to 3-5.]

### Concerns
[Bullet list: what declined or needs attention, with numbers.
 Don't soften. "Rankings dropped on 12 target terms" not
 "some keywords experienced slight fluctuations."]

### Recommendations
[Numbered list: specific actions, prioritized by impact.
 Each recommendation ties to a finding above.]

### Data limitations
[One line per limitation: what's missing, what can't be
 assessed, what caveats apply to the data.]
```

### 5. Apply the right framing

**For positive periods:** Lead with the wins. Quantify the impact.
Connect improvements to actions taken. Don't over-celebrate - state
what happened, credit the work, move to what's next.

**For negative periods:** Lead with what happened, then why, then what
to do. No spin. "Organic traffic declined 18% month-over-month" not
"we saw some softening in organic metrics." Name the cause if the
data supports it. If the cause is unclear, say so - don't speculate.

**For mixed periods:** Lead with the most significant finding (positive
or negative). Don't bury bad news behind good news.

### 6. Comparison logic

When building period-over-period comparisons:
- **State the comparison explicitly.** "November vs. October" or
  "Q3 2026 vs. Q3 2025" - never assume the reader knows the baseline.
- **Use consistent comparison periods.** Don't compare MoM for traffic
  and YoY for rankings in the same report without flagging it.
- **Account for seasonality.** If the business is seasonal, YoY
  comparisons are more useful than MoM. Flag when MoM changes may
  reflect seasonality rather than performance.
- **Account for calendar differences.** November has 30 days, October
  has 31. A 3% traffic drop may be a calendar artifact. Flag it.

## Output format

**Default:** Plain text, structured with headers, ready to paste into
slides or a document. The operator builds the final deliverable.

**If the operator asks for a specific format:**
- Excel workbook → data tables + summary tab
- Slides/deck → concise points, one theme per slide, visual-ready
- Document → full narrative with headers

## Lite mode

When lite mode is active:
- Skip the executive summary and recommendations sections
- Performance overview table + one-line key finding per theme
- Concerns as a flat list with numbers only

```
**Period:** [dates] | **Sources:** [list]

| Metric | Current | Prior | Change |
|---|---|---|---|
| [metric] | [value] | [value] | [delta] |

**Key findings:**
- [theme]: [one-line finding with number]
- [theme]: [one-line finding with number]

**Concerns:**
- [issue] - [number]
```

## Execution rules
- **Start with the performance table.** Don't narrate your analysis
  plan. First output = the structured report.
- **Don't ask for data the operator didn't offer.** Work with what's
  provided. Note gaps in the data limitations section.
- **Don't explain what metrics mean.** The operator knows what CTR is.
- **Don't pad thin data.** If only traffic numbers were provided, the
  report covers traffic. Don't create empty sections for rankings,
  conversions, etc.
- **One ask maximum.** If you need to know the audience, ask. That's
  the only question. Everything else, make the reasonable call.

## Rules
- **Never invent data.** Every number comes from the operator's input.
  If a metric wasn't provided, it doesn't appear in the report.
- **Position and CTR rules apply.** Lower position number = better.
  CTR evaluated relative to position.
- **Attribute changes honestly.** Explain the driver if data supports
  it. If not, say the cause is unclear.
- **No spin.** Declines are stated plainly. The fix is in the
  recommendations, not in the framing.
- **Date every data point.** The reader needs to know the reporting
  period for every metric. No undated numbers.
- **Cite the source.** "GSC data, Nov 1-30" not just the number.
  Data provenance is non-negotiable.
- **Check style-feedback.md.** The operator's saved writing preferences
  apply to report narratives.
- **Blueprint wins.** If a blueprint exists for this report type,
  follow it instead of the built-in structure.
- **Run the delivery check.** After drafting, run the delivery check in CLAUDE.md
  (Bulletproof triage on claims, an Unslopify pass on the narrative, the
  script check, and the check block) before delivery. Offer the full
  `bulletproof` gauntlet on any claim the triage marks CONDITIONAL.
