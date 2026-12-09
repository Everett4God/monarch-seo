---
name: monthly-report
description: Build a fresh monthly SEO report from the client's report blueprint - fetch data, guide data acquisition, and draft the report.
---

# Monthly Report Generator

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: the blueprint's data map: Search Console, GA4, Semrush or Ahrefs, PageSpeed Insights.

## When to use
When the user wants to build this month's SEO report. Requires a report blueprint from
the `template-learn` skill (or a report template uploaded to the project).

## Required input
- A confirmed report blueprint or template in the project
- The reporting month (or confirm with the user: "Building the report for [month year]?")

## Process

### 1. Confirm the reporting period
- Determine the reporting month from context or ask the user
- Calculate the exact date ranges using the blueprint's date logic (reporting period,
  comparison period, YoY period, etc.)
- Confirm with the user: "Building the [Month Year] report. Reporting period: [dates].
  Comparing to: [dates]. Correct?"

### 2. Check connectors
Before fetching, check which data connectors are available:
- **Google Search Console** - rankings, clicks, impressions, CTR, index coverage
- **Google Analytics 4** - traffic, conversions, engagement
- **SEMrush / Ahrefs** - keyword tracking, competitive data, backlinks
- **PageSpeed Insights** - Core Web Vitals

For each data source the blueprint requires, use the best available method (MCP →
API → browser → manual export). If a key connector is missing, recommend it and
provide manual export steps. See `CONNECTORS.md` for setup.

### 3. Fetch available data
Using the blueprint's data map, pull what's accessible:
- **Connectors/MCP tools** - Fetch from any connected data sources automatically
- **Web sources** - Pull publicly available data if applicable
- Report what was fetched and what's still needed

### 3. Guide data acquisition
For every data point that can't be fetched automatically:
- Walk the user through pulling it, one source at a time
- Give exact instructions from the blueprint's acquisition guide:
  - Where to go (URL or tool name)
  - What filters to set
  - What date range to select
  - What format to export or how to copy it
- Accept data as: pasted text, uploaded CSV/Excel, screenshots, or typed numbers
- Confirm each data set as received: "Got it - [source] data for [date range]. Moving on."
- Track progress: "Still need: [remaining items]"

Do not rush the user. Wait for each data set before moving to the next. If the user
wants to skip a section or data point, note it and move on.

#### Helper scripts

This skill's `scripts/` folder has two parsers. Run them on the files instead of
reading raw CSVs (`python3 -I`, or `python -I` on Windows; from a client folder
the path starts `../../.claude/skills/monthly-report/scripts/`):
- `gsc-export-parser.py <export.zip | folder | Queries.csv ...>` for a Search
  Console Performance export: exact totals, top rows, position buckets, CTR by
  band, striking distance, movers for compare exports, the daily trend.
- `ga4-export-parser.py <export.csv>` for a GA4 report export: exact totals for
  additive metrics, top rows, period changes when the export has a date
  comparison. Users, rates and averages are never summed; use GA4's own totals.
- For the Core Web Vitals section, run page-reader's `psi-fetch.py` and
  `crux-fetch.py` (see that skill).

Each prints a short summary and saves every row in `full_data_path`. Every
`source_limits` note (for example, the 1,000-row Search Console export cap) goes
into the report next to the data it affects. If this session can't run scripts
(a Claude Desktop Project) or a parser returns an `error`, read the file directly.

### 4. Validate the data
Before drafting, check the data for:
- **Completeness** - Is every section's data accounted for? Flag gaps.
- **Consistency** - Do the numbers make sense relative to each other? (e.g., clicks
  shouldn't exceed impressions, CTR should equal clicks ÷ impressions)
- **Date alignment** - Is all data from the same reporting period?
- **Anomalies** - Any dramatic spikes or drops that should be called out in the narrative

Raise anything that looks off: "The organic traffic number seems [high/low] compared to
last month. Want me to use it as-is, or double-check the source?"

### 5. Build the first draft
Using the blueprint's template, populate every section:
- **Data sections** - Fill in all metrics, tables, and chart data exactly as the template
  structures them
- **Comparisons** - Calculate all period-over-period changes, clearly showing direction
  (improved/declined) and magnitude
- **Narrative sections** - Write analysis following the client's style and voice:
  - What happened (the data)
  - Why it matters (the impact)
  - What to do about it (the action)
- **Recommendations** - Based on the data, provide actionable next steps tied to specific
  findings

### 6. Review with the user
Present the draft and ask for feedback:
- "Here's the first draft. I'll walk you through it section by section, or you can
  review it all and tell me what to change."
- Apply revisions as upgrades - each draft stronger than the last
- Track what version you're on if multiple rounds of edits

## Output format
Match the blueprint's template structure exactly. If the original report was slides, format
for slides (concise, one idea per slide, visual-ready). If it was a document, format as a
document.

Output as plain text unless the user asks for a specific format. The user builds the final
slides/document.

## Lite mode

When lite mode is active:
- Skip narrative analysis sections - data tables and deltas only
- One-sentence "key takeaway" per section instead of full commentary
- Skip the summary/executive overview - the data is the story

## Execution rules
- **Don't explain the report-building process.** Start with confirming
  the reporting period, then move straight to data acquisition.
- **Ask for all missing data at once.** "I need these 4 exports: [list]."
  Not one at a time.
- **Fill the blueprint, don't narrate filling it.** The operator sees the
  draft report, not a step-by-step of how you built it.

## Core rules
- **Never invent data.** Missing = placeholder, flagged. Never filled in.
- **Respect the blueprint.** Don't add or remove sections without asking.
- **Position and CTR rules apply.** Lower position number = better. CTR
  evaluated relative to position.
- **Attribute changes correctly.** Explain the driver if data supports it.
  If not, say the cause is unclear.
- **No spin.** A bad month is a bad month. Frame honestly.
- **Check style-feedback.md.** The operator's saved writing preferences
  apply to all report narratives. This is the highest-priority style source.
- **Run the delivery check.** After drafting, run the delivery check in CLAUDE.md
  (Bulletproof triage on claims, an Unslopify pass on the narrative, the
  script check, and the check block) before delivery. Offer the full
  `bulletproof` gauntlet on any claim the triage marks CONDITIONAL.
