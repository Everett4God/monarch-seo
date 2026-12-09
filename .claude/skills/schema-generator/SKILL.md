---
name: schema-generator
description: Generate valid JSON-LD structured data markup for any page type. Tracks which schema types trigger rich results, maps, AI features, and other search outcomes. Called by other skills when schema opportunities are spotted.
---

# Schema Generator

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: the live page through page-reader, existing structured data.

## When to use
- When the operator asks for schema markup for a page
- When another skill (content-brief, technical-audit, serp-analysis) identifies a schema
  opportunity - those skills should call this one rather than generating schema themselves
- When auditing existing structured data on a page
- When checking which schema types are relevant for a specific search outcome

## Required input
- Page type or desired schema type, OR
- A URL to audit for schema opportunities, OR
- A question about which schema types apply to a specific use case

## Connectors used
- **Playwright** (default browser, one-time setup) - for auditing live pages' existing structured data
- **page-reader** - called when a URL is provided for schema audit. Its
  `fetch-page.py` helper lists every schema type found and whether it is in the
  source HTML or injected by JavaScript. The full JSON-LD blocks, verbatim, are in
  its `full_data_path` file (`rendered.extraction.schema_blocks`, or
  `source.extraction.schema_blocks` when there was no render)

See `CONNECTORS.md` for setup.

## Critical references
- **Schema type authority:** schema.org - all types, properties, and valid values
- **Rich result eligibility:** Google's structured data docs - which types trigger which
  search features
- **Schema registry:** `references/google/schema-registry.md` - the living reference that
  maps types to search outcomes, tracks status changes, and flags deprecations
- **Bing structured data:** `references/bing/structured-data.md` - Bing-specific support

Always consult the registry before generating markup or advising on schema strategy.

## Process

### For generating markup:
1. **Identify the right schema type(s)** - Based on the page content and goals, recommend
   the most impactful type(s). Check the registry for current rich result eligibility.
2. **Check the registry status** - Is this type currently eligible for rich results?
   Recently deprecated? Still recommended despite no rich result? Note the status.
3. **Generate valid JSON-LD** - Produce complete markup following schema.org specs and
   Google's structured data guidelines.
4. **Include all required fields** - Check Google's docs for required vs. recommended
   fields for the specific type.
5. **Validate** - Flag missing required fields, suggest valuable optional fields.
6. **State the expected outcome** - What search feature(s) this markup enables, with
   caveats (eligibility ≠ guarantee).

### For auditing existing markup:
1. Check validity against schema.org
2. Check completeness against Google's required/recommended fields
3. Check the registry for current status of each type found
4. Recommend additions, fixes, or removals

### When called by another skill:
Return the JSON-LD and a one-line status note. Keep it concise - the calling skill
handles the context.

## Output format

```
## Schema: [type] for [page/purpose]

**Status:** [from registry - Active rich result / Deprecated rich result / Valid, no
rich result / Beta]
**Rich result type:** [what it triggers, or "None currently"]
**Other benefits:** [AI feature eligibility, Knowledge Graph, Maps, etc.]
**Platform:** [Google / Bing / Both - note differences]

### JSON-LD

```json
{
  "@context": "https://schema.org",
  "@type": "[Type]",
  ...
}
```

### Field status
| Field | Status | Notes |
|---|---|---|
| [field] | Required | [note] |
| [field] | Recommended | [adds value because...] |

### Expected outcome
[What this markup makes the page eligible for in search, with appropriate caveats]

### Testing
- Rich Results Test: https://search.google.com/test/rich-results
- Schema Markup Validator: https://validator.schema.org/
```

## Lite mode

When lite mode is active, output the JSON-LD block only. No explanation
of the types, no field descriptions, no implementation notes. Just valid
JSON-LD ready to paste into the page.

## Execution rules
- **Output the JSON-LD first.** The code block is the deliverable. Notes
  and caveats come after, if needed.
- **Don't explain what structured data is.** The operator knows.
- **Don't list all possible types.** Generate what the page needs. If
  the operator wants to explore options, they'll ask.

## Rules
- **JSON-LD only.** Don't generate Microdata or RDFa unless asked.
- **Never guarantee a rich result.** Eligibility ≠ display.
- **Check the registry before advising.**
- **Multiple types on one page is fine.**
- **Schema must match page content.**
- **Deprecated rich results ≠ remove the schema.**
- **Platform-specific.** Note when Bing and Google differ.
