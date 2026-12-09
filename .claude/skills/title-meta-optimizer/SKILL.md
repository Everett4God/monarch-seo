---
name: title-meta-optimizer
description: Batch rewrite title tags, meta descriptions, and H1s for a set of URLs - grounded in actual page content and keyword research. Outputs an implementation-ready table with before/after and character counts.
---

# Title & Meta Description Optimizer

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: the live pages through page-reader or a crawl export, Search Console clicks and CTR, keyword map.

Batch rewrite title tags, meta descriptions, and H1s for a set of URLs.
Every rewrite is grounded in the page's actual content and keyword
research - not just keyword data alone.

Delivered as an Excel workbook (.xlsx). Multiple page types get separate
tabs.

## Trigger

Operator provides a list of URLs with assigned keywords (and ideally
monthly average search volume) plus rewrite instructions: tone, brand
suffix rules, keyword placement preferences, or specific problems to fix.

## Inputs

**Required:**
- URLs to optimize (list, CSV, pasted table, or crawl export)
- Keywords assigned to each URL with monthly average search volume
- Rewrite direction from the operator - what to optimize for, any
  constraints, brand naming rules

**Optional:**
- GSC data (impressions, CTR, position) for each URL
- Current titles, descriptions, and H1s (if not provided, the skill
  reads them)
- Screaming Frog export with existing metadata
- Page type labels (e.g., "product," "category," "blog") - if not
  provided, the skill groups by detected page type

## Process

### 1. Read existing metadata

For each URL, get the current title tag, meta description, and H1.
Sources in order:
- Provided in the input (crawl export, pasted table)
- Read live via `page-reader` skill

### 2. Read on-page content

For every URL being optimized, read the page content. This is not
optional - titles, descriptions, and H1s must reflect what the page
actually says, not just what keywords suggest.

Use `page-reader` to get:
- H1 and subheadings
- Opening paragraph / above-the-fold content
- Primary topic and entities on the page
- Product/service details if applicable
- Any unique value propositions or differentiators

The description must be **on-page accurate**: every claim in the meta
description must be substantiated by content that exists on the page.
Do not write a description that promises something the page does not
deliver.

### 3. Analyze keyword context

For each URL, incorporate the assigned keywords and their search volume:
- Primary keyword = highest-volume assigned keyword (unless the operator
  specifies otherwise)
- Secondary keywords = remaining assigned keywords, ordered by volume
- If GSC data is also provided, cross-reference: flag any URL where the
  assigned keywords differ significantly from what the page actually
  ranks for (the keyword mapping may need revisiting)
- Note current position and CTR when available - flag pages where CTR
  is below expected for their position

### 4. Apply operator's rewrite direction

The operator's instructions set the rules. Common directions include:
- Brand suffix format (e.g., "| Brand Name" or "- Brand Name")
- Tone (e.g., "action-oriented," "informational," "commercial")
- Keyword placement preferences (front-load, natural integration)
- Specific problems to fix (duplicates, truncation, missing)

The operator's direction wins over any default. If no direction is
given for a specific aspect, apply these defaults:
- Front-load the primary keyword in the title when it reads naturally
- Write descriptions as a clear, specific summary of the page content
- H1 should match the title's intent but does not need to be identical
- Use active voice

### 5. Write optimized metadata

**Title tag rules:**
- **60 characters max.** No exceptions. Count includes spaces.
- Pixel width varies by character - titles with many wide characters
  (W, M, uppercase) may truncate earlier. Flag any title over 55
  characters that is heavy on wide characters.
- Must contain the primary keyword
- Must accurately represent the page content
- Brand suffix counts toward the 60-character limit

**Meta description rules:**
- **155 characters max.** Count includes spaces.
- Must be a truthful summary of the on-page content - no bait, no
  claims the page doesn't support
- Include the primary keyword naturally (Google bolds matching terms)
- Include a clear value proposition or specific detail that
  differentiates from competing results
- Avoid generic filler ("Learn more," "Find out," "Discover")
- Write complete sentences that make sense if Google truncates
  mid-description - front-load the most important information

**H1 rules:**
- Must contain the primary keyword
- Should align with the title tag's intent but can be longer or more
  descriptive - the H1 is not constrained to 60 characters
- Must match the page's actual content and user intent
- One H1 per page - if the page currently has multiple H1s, flag it
  in the Notes column

### 6. Group by page type

Before building the workbook, group URLs by page type:
- Use operator-provided labels if available
- Otherwise detect from URL patterns and content (e.g., /products/,
  /blog/, /category/, /location/)
- Common groupings: Product pages, Category/listing pages, Blog/article
  pages, Location pages, Service pages, Landing pages
- Each group becomes a separate tab in the workbook

### 7. Check connectors

Before reading pages, check for available tools:

- **Playwright** (default browser, one-time setup): render pages and extract content
- **page-reader skill**: full visual page analysis
- **Screaming Frog MCP** (v24): batch pull current titles and descriptions

If no connector is available, ask the operator to provide current
metadata and on-page content, or paste a Screaming Frog export.

## Output format - Excel workbook (.xlsx)

Deliver as an Excel file via the Microsoft connector (expected to be
available). Each tab is a page type.

### Tab naming

Name each tab after the page type: "Product Pages," "Blog Posts,"
"Category Pages," etc. Keep tab names short - Excel truncates at 31
characters.

### Columns (same on every tab)

| Column | Content |
|---|---|
| A: URL | Full URL |
| B: Keywords | All assigned keywords in a single cell, one per line, each formatted as `keyword - X,XXX MSV` (monthly search volume unless otherwise indicated). Use in-cell line breaks (Alt+Enter in Excel). Primary keyword first. |
| C: Original Meta Title | Current title tag, verbatim |
| D: Recommended Meta Title | Rewritten title |
| E: Recommended Meta Title Characters | `=LEN(D2)` formula - not a hardcoded number |
| F: Original Meta Description | Current meta description, verbatim |
| G: Recommended Meta Description | Rewritten description |
| H: Recommended Meta Description Characters | `=LEN(G2)` formula |
| I: Original H1 | Current H1 tag, verbatim |
| J: Recommended H1 | Rewritten H1 |
| K: Notes | Brief explanation of changes (1-2 sentences): what changed and why |

### Formula requirements

Character count columns **must use `=LEN()` formulas** (title chars:
`=LEN(D2)`, description chars: `=LEN(G2)`), not static numbers. This
lets the operator edit a recommendation and see the character count
update live.

### Conditional formatting

Apply conditional formatting to the character count columns:
- **Green** (≤55 for titles, ≤150 for descriptions): safe, room to edit
- **Yellow** (56-60 for titles, 151-155 for descriptions): at or near limit
- **Red** (>60 for titles, >155 for descriptions): over limit, must fix

### Summary tab

Add a "Summary" tab as the first tab with:
- Total URLs optimized
- Breakdown by page type (tab name + count)
- Count of titles changed vs. unchanged
- Count of descriptions changed vs. unchanged
- Count of H1s changed vs. unchanged
- Flagged items: URLs where on-page content doesn't match keyword
  targets (may need content work, not just metadata)
- Any URLs where the rewrite direction was ambiguous

### Formatting

- Header row: bold, frozen
- Column widths: auto-fit to content (URL and description columns wider)
- Text wrap on keyword, description, and notes columns

## Character counting

Count every character including spaces. The `=LEN()` formula handles
this in the workbook, but verify counts before delivery - do not deliver
a workbook where any recommended title exceeds 60 or description exceeds
155 characters. If a rewrite lands at exactly 60 or 155, note "at limit"
in the Notes column.

## Lite mode

When lite mode is active, skip the Summary tab and Notes column.
Deliver the workbook with columns A-J only (no Notes). Group all
URLs on one tab unless there are 3+ distinct page types.

## Execution rules
- **Go straight to reading pages.** Don't narrate the plan. First output
  the operator sees is the finished workbook.
- **Don't explain character limits.** The operator knows. Just stay
  within them.
- **Don't explain why a rewrite is better.** The Notes column gets
  "Changed: [what changed]" - not why title tags matter.
- **One rewrite per URL.** Don't offer alternatives or options unless
  the operator asks.
- **Fill every column for every row.** No "see above" or "same as
  previous." Each row is self-contained.

## Writing quality

All output follows the `writing-style` skill rules. Meta descriptions
are especially prone to AI-sounding filler - no "comprehensive,"
"elevate," "unlock," "solutions," or any word on the banned list.
Write like a human editor who has 155 characters to earn a click.

## Export fallback

When no live page access is available:
1. Ask the operator for a Screaming Frog or crawl tool export with
   columns: URL, Title, Meta Description, H1, Word Count
2. Accept pasted tables, CSV, or uploaded files
3. Work from what's provided - state "on-page content not verified"
   in the Notes column for any URL where only the title and description
   were available without page content
