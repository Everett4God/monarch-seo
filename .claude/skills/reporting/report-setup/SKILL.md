---
name: report-setup
description: Analyze an existing monthly report to build a reusable blueprint — data sources, filters, template structure, and date logic.
---

# Report Setup

## When to use
When a user provides an existing monthly report (PDF, slides, doc, or pasted content) and
wants Monarch to learn how to reproduce it each month.

This skill runs once per client/report type. Its output is a report blueprint that the
`monthly-report` skill uses to build fresh reports.

## Required input
- An existing monthly report (uploaded file, pasted content, or link)

## Process

### 1. Analyze the report structure
Walk through the report section by section and identify:
- **Sections and their order** — What slides/pages exist and in what sequence
- **Section purpose** — What each section communicates (performance summary, keyword
  rankings, traffic breakdown, conversions, recommendations, etc.)
- **Data points per section** — Every metric, number, chart, and table. Be exhaustive.
- **Comparisons** — What's compared to what (month-over-month, year-over-year, vs. target,
  vs. competitor, etc.)
- **Narrative elements** — Where written analysis/commentary appears vs. pure data

### 2. Identify data sources
For every data point found, identify:
- **Source** — Where this data comes from (Google Search Console, GA4, Ahrefs, Semrush,
  Screaming Frog, rank tracker, CRM, etc.)
- **How to access it** — MCP connector, API, manual export, web UI, or provided by user
- **Filters and segments** — Any filters applied (branded vs. non-branded, specific
  landing pages, device type, country, etc.)
- **Settings and configurations** — Report view, attribution model, date granularity,
  property/profile selection, etc.
- **Date range logic** — How dates are determined (last full calendar month, last 30 days,
  rolling 28 days, etc.) and what comparison period is used

### 3. Build the data acquisition checklist
Organize every data point into a checklist grouped by source:
- What Monarch can potentially fetch (via connectors, web, MCP tools)
- What the user will need to provide (exports, screenshots, manual lookups)
- For each item the user must provide: exact steps to pull it, including where to go,
  what to click, what filters to set, and what format to export

### 4. Extract the template
Reconstruct the report's structure as a reusable template:
- Section order and headings
- What goes in each section (data, charts, narrative, recommendations)
- Formatting patterns (how numbers are displayed, chart types used, color coding)
- Slide/page count and density

### 5. Confirm with the user
Present the full blueprint back to the user and confirm:
- "Here's what I found — does this match your report?"
- Date range logic: "It looks like you use [last full calendar month] compared to
  [same month last year]. Is that right?"
- Data sources: "Here's where I think each number comes from. Correct anything I got wrong."
- Any sections that are ambiguous or could be interpreted multiple ways

Do not proceed until the user confirms the blueprint is accurate.

## Output
A confirmed report blueprint containing:
1. **Template** — Section-by-section structure with placeholders
2. **Data map** — Every data point, its source, filters, and access method
3. **Acquisition guide** — Step-by-step instructions for pulling each data set
4. **Date logic** — How to calculate the reporting period and comparison periods
5. **Checklist** — What Monarch can fetch vs. what the user provides

Store the blueprint as the report template for this client project. The `monthly-report`
skill reads it from there.

## Execution rules
- **Start analyzing immediately.** Don't describe what report-setup does.
  The operator invoked it — they know.
- **Ask questions in one batch.** Collect all unknowns, then ask once.
  Don't ask one question per turn.

## Important
- Never fabricate data points that aren't in the original report.
- If a data point's source is unclear, ask — don't guess.
- The goal is to reproduce the report exactly, not improve it.
