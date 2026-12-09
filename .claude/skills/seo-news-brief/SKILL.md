---
name: seo-news-brief
description: Produce the monthly SEO News Brief as a PowerPoint deck or plain text - 5 to 7 sourced news items from the prior calendar month, each with Summary, Impact, Next Steps, and primary-source links. Use when asked for the SEO news brief, monthly SEO recap, news items for the deck, or the news deck. Not for evergreen SEO how-to content.
---

# SEO News Brief

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: official search engine announcements and the past month's search news.

## Purpose
Produce a monthly SEO News Brief: 5 to 7 sourced, written news items for client decks.
The brief reads like the team's own take on the original source, with a clear "what
clients should do" for every item.

The trade press mostly restates platform announcements. This skill traces every item to
its primary source and adds original analysis.

## Connectors used
- **Playwright** (default browser, one-time setup) - for fetching primary source pages during the trace-back step
- **Firecrawl** (optional) - backup for content extraction from source articles

See `CONNECTORS.md` for setup.

## Output modes

### Default: PowerPoint deck
Build a `.pptx` file using the pptx skill. If a deck template exists (see Template
support below), use it. If not, use a clean professional layout.

### Fallback: Plain text
If the operator asks for text instead of a deck, or if PowerPoint tooling is unavailable,
deliver as plain copyable text in the chat reply, items separated by a horizontal rule.

## Template support
The skill checks for templates in this order:
1. **Client template:** `templates/reporting/news-brief-template.pptx` - client-branded
2. **Company template:** `templates/reporting/company-news-brief-template.pptx` - internal
   team template (the "master" deck that gets uploaded into client decks)
3. **No template:** Build a clean deck from scratch with professional formatting

When a template exists, match its layout, fonts, and color scheme. Populate content into
the template's slide structure.

## Inputs and defaults
All inputs are optional. The skill runs with zero arguments and sensible defaults.

| Input | Default | Notes |
|---|---|---|
| Target month | Previous calendar month | Computed at runtime from today's date. Never from memory. Run on Dec 3 means November. |
| Item count | 5 to 7 | Fewer than 5 means the month was thin; say so rather than padding. |
| Exclusions | None | Topics or headlines the operator already covered. Skip them. |
| Client focus | None | Optional vertical (B2B, ecommerce, higher ed, healthcare) to tilt Next Steps wording. Never narrows sourcing. |
| Output mode | PowerPoint | Set to "text" for plain text output. |

**Required tool access:** Web search and page fetch. The skill must refuse to run from
memory alone. A news brief built from training data is wrong by definition.

## Workflow

The skill runs in four passes. Sourcing and verification happen before any writing.

### Pass 1: Sweep
First, check `references/changelog/weekly-reviews.md` for the target month's weekly
review entries. These are the starting candidate list.

Then do a gap-fill sweep: search across trusted outlets and platform channels for items
the weekly reviews may have missed. Use queries from
`references/search-queries.md` with the target month and year filled in.

Build a candidate list of 10 to 12 before cutting.

### Pass 2: Trace to source
For every candidate, find the originating artifact: platform blog post, status dashboard
entry, help doc change, official social post, or spokesperson statement.

Fetch and read the original page. If the trade article adds nothing beyond the platform
post, the platform post is the source and the trade article is at most a secondary link.

Classify each candidate using the evidence tiers (see `references/sourcing-rules.md`):
- **Tier 1:** Official platform announcement or documentation
- **Tier 1 (statement):** Platform spokesperson quote given to press
- **Tier 2:** Original research/analysis with published methodology
- **Tier 3:** Trade press coverage interpreting a primary source
- **Tier 4:** Speculation, opinion, anecdotal - never a source for the brief

### Pass 3: Cut to 5-7
Rank by client impact, not by coverage volume. Prefer a mix:
- At least one ranking or spam item
- At least one measurement or Search Console item
- At least one AI surface item (AI Overviews, AI Mode)
- One technical or tooling item when available

Drop anything outside the date window and anything on the exclusions list.

### Pass 4: Write, check, build
Draft each item in the fixed format (see `references/format.md`), run the QA checklist,
then build the deck or deliver as text.

**Timing:** The skill should take a few minutes, not an hour. If a candidate needs more
than two fetches to pin down a primary source, note the weak sourcing and move on.

## QA checklist
Run before delivering. Any failed check means fix it, not caveat it.

- [ ] Every item's original source was fetched and read, not inferred from a search snippet
- [ ] Every source date falls inside the target month (one following-month item allowed
  if clearly stronger than alternatives)
- [ ] The first link on every item is the primary source and it resolves
- [ ] No two items share the same originating post
- [ ] Sources vary: no single outlet is the source line for more than two items
- [ ] Style rules from the client/project style guide are followed (check for formatting
  preferences like em-dash usage, capitalization conventions)
- [ ] Every number has a unit and an attributed source
- [ ] Every Next Steps block starts with an action verb and names what to check first
- [ ] Summary blocks are under 50 words
- [ ] Items on the exclusions list were skipped
- [ ] Closing note flags any item sourced only to a press statement or social post
- [ ] No quote longer than 15 words, and no more than one quote per source

## Lite mode

When lite mode is active:
- Deliver as plain text only (skip PowerPoint build)
- Skip the closing note
- Compact item format:

```
**[n]. [Headline]** (Tier [n])
Source: [primary URL] ([date])
Impact: [one sentence]
Action: [one sentence starting with a verb]
```

No Summary/Impact/Next Steps sections - just the compact format above.

## Execution rules
- **Don't narrate Pass 1-4.** The operator sees the finished brief,
  not a play-by-play of your research process.
- **Don't explain why you chose these items.** The mix speaks for itself.
  Save the meta-commentary for the closing note (full mode only).
- **Start with the first item.** No introduction, no "Here's your
  November news brief." The title slide or the first item IS the brief.

## Closing note
Every brief ends with a short note:
- Flag any item whose only source is a statement to the press or a social post
- Flag any strong item that fell just outside the date window
- Note if the month was thin (fewer than 5 strong candidates)

## Logging
After delivery, append each item's headline and primary URL to
`references/changelog/monthly-briefs.md` so the skill avoids repeats across months.
