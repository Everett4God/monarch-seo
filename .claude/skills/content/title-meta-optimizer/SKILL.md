# Title & Meta Description Optimizer

Batch rewrite title tags and meta descriptions for a set of URLs. Every
rewrite is grounded in the page's actual content — not just keyword data.

## Trigger

Operator provides a list of URLs (or a GSC/crawl export with URLs) and
rewrite instructions: target keywords, tone, brand suffix rules, or
specific problems to fix (too long, duplicate, low CTR, missing).

## Inputs

**Required:**
- URLs to optimize (list, CSV, pasted table, or crawl export)
- Rewrite direction from the operator — what to optimize for, any
  constraints, brand naming rules, keyword targets

**Optional:**
- GSC data (keywords, impressions, CTR, position) for each URL
- Current titles and descriptions (if not provided, the skill reads them)
- Screaming Frog export with existing title/meta data

## Process

### 1. Read existing metadata

For each URL, get the current title tag and meta description. Sources in
order:
- Provided in the input (crawl export, pasted table)
- Read live via `page-reader` skill

### 2. Read on-page content

For every URL being optimized, read the page content. This is not
optional — titles and descriptions must reflect what the page actually
says, not just what keywords suggest.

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

If GSC data is provided:
- Identify the primary keyword(s) each URL ranks for or targets
- Note current position and CTR — flag pages where CTR is below
  expected for their position (title/description is the likely problem)
- Note impression volume to prioritize high-impact rewrites

If no GSC data, work from the operator's keyword targets and what the
on-page content signals as the primary topic.

### 4. Apply operator's rewrite direction

The operator's instructions set the rules. Common directions include:
- Brand suffix format (e.g., "| Brand Name" or "— Brand Name")
- Tone (e.g., "action-oriented," "informational," "commercial")
- Keyword placement preferences (front-load, natural integration)
- Specific problems to fix (duplicates, truncation, missing)

The operator's direction wins over any default. If no direction is
given for a specific aspect, apply these defaults:
- Front-load the primary keyword in the title when it reads naturally
- Write descriptions as a clear, specific summary of the page content
- Use active voice

### 5. Write optimized metadata

**Title tag rules:**
- **60 characters max.** No exceptions. Count includes spaces.
- Pixel width varies by character — titles with many wide characters
  (W, M, uppercase) may truncate earlier. Flag any title over 55
  characters that is heavy on wide characters.
- Must contain the primary keyword
- Must accurately represent the page content
- Brand suffix counts toward the 60-character limit

**Meta description rules:**
- **155 characters max.** Count includes spaces.
- Must be a truthful summary of the on-page content — no bait, no
  claims the page doesn't support
- Include the primary keyword naturally (Google bolds matching terms)
- Include a clear value proposition or specific detail that
  differentiates from competing results
- Avoid generic filler ("Learn more," "Find out," "Discover")
- Write complete sentences that make sense if Google truncates
  mid-description — front-load the most important information

### 6. Check connectors

Before reading pages, check for available tools:

- **Playwright** (bundled): render pages and extract content
- **page-reader skill**: full visual page analysis
- **Screaming Frog MCP** (v24): batch pull current titles and descriptions

If no connector is available, ask the operator to provide current
titles/descriptions and on-page content (H1, first paragraph) for each
URL, or paste a Screaming Frog export.

## Output format

For each URL, present a table row:

| URL | Current Title | Current Description | New Title | Chars | New Description | Chars | Notes |
|---|---|---|---|---|---|---|---|

**Chars columns** show the exact character count. Flag any title over 60
or description over 155 in the Notes column.

After the table:

- **Change summary:** How many titles changed, how many descriptions
  changed, how many were already fine
- **Flagged items:** Any page where the on-page content doesn't match
  the keyword target well (the page may need content work, not just a
  metadata rewrite)
- **Operator review needed:** Any URL where the rewrite direction was
  ambiguous or conflicting

## Character counting

Count every character including spaces. Do not approximate — run an
exact count on every title and description before including it in the
output. If a rewrite lands at exactly 60 or 155, note it as "at limit"
so the operator knows there is zero room for edits.

## Writing quality

All output follows the `writing-style` skill rules. Meta descriptions
are especially prone to AI-sounding filler — no "comprehensive,"
"elevate," "unlock," "solutions," or any word on the banned list.
Write like a human editor who has 155 characters to earn a click.

## Export fallback

When no live page access is available:
1. Ask the operator for a Screaming Frog or crawl tool export with
   columns: URL, Title, Meta Description, H1, Word Count
2. Accept pasted tables, CSV, or uploaded files
3. Work from what's provided — state "on-page content not verified"
   for any URL where only the title and description were available
   without page content
