---
name: search-status
description: Freshness and accuracy middleware — verifies recency-sensitive information against primary sources, propagates updates to reference files, and flags affected skills. Called before any time-sensitive operation, and by monarch-tasks to process weekly findings.
---

# Search Status

## Purpose
This skill is the accuracy layer for the entire Monarch system. It ensures that any
recency-sensitive claim, recommendation, or data point is verified against current
primary sources before being used. When it finds changes, it updates the affected
reference files and flags every skill that depends on those files.

No other skill should independently verify recency-sensitive information or update
reference files during normal operation. They call search-status instead.

## When to use

### Automatically (called by other skills)
- **Before any recency-sensitive operation:** When a skill is about to make a claim about
  current Google behavior, SERP features, algorithm status, or any fact that could have
  changed since the reference file was last reviewed.
- **During monarch-tasks Monday review:** monarch-tasks finds news items, then hands each
  one to search-status for verification and propagation.
- **During feed-update:** After classifying an article's claims, feed-update calls
  search-status to verify Tier 1 and Tier 2 findings and propagate confirmed changes.

### Manually (operator calls directly)
- "Check if [X] is still current"
- "Is [feature/policy/behavior] still how it works?"
- "Update the references for [topic]"
- "Run a freshness check"

## Connectors used
- **Playwright** (bundled) — for fetching and rendering primary source pages
- **Firecrawl** (optional) — backup for content extraction from source pages

See `CONNECTORS.md` for setup.

## Primary sources (checked directly, not from reference files)

### Google
- Search Status Dashboard: https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history
- Search Central Blog: https://developers.google.com/search/blog
- Search doc updates feed: https://developers.google.com/search/updates
- Search Essentials: https://developers.google.com/search/docs/essentials
- Structured data gallery: https://developers.google.com/search/docs/appearance/structured-data/search-gallery

### Bing
- Bing Webmaster Blog (check via web search — JS-rendered site)

### AI search platforms
- OpenAI announcements (check via web search)
- Perplexity docs: https://docs.perplexity.ai
- Google AI features: https://developers.google.com/search/docs/appearance/ai-features

## Process

### 1. Identify what needs checking
Determine which claim, fact, or reference is recency-sensitive:
- Is it about a specific Google feature or behavior? → Check Google source
- Is it about ranking factors or algorithm changes? → Check Search Status Dashboard + blog
- Is it about structured data/schema eligibility? → Check schema gallery + registry
- Is it about SERP features or AI Overviews? → Check AI features docs + Search Central blog
- Is it about another platform? → Check that platform's primary source
- Is it a general SEO best practice? → Check if the underlying reference file is stale

### 2. Check the verification cache
Before hitting external sources, check if this topic was already verified in the current
session:
- If verified within the last 30 minutes in this session: use the cached result
- If verified today in a previous session: note it was checked today, but re-verify if
  the operator asks or if it's critical
- If not verified today: proceed to verification

### 3. Verify against primary sources
Fetch or search the relevant primary source. Compare what it says against what the
reference file currently states.

**Possible outcomes:**
- **Match:** Reference is current. Note verification date.
- **Minor update:** Wording changed but meaning is the same. Update reference file.
- **Significant change:** A feature, policy, or behavior has changed. This triggers the
  full update process.
- **Source unavailable:** Cannot reach the primary source. Flag as unverified — do not
  treat the reference as current.

### 4. Update affected references (if change found)
When a significant change is confirmed:

1. **Draft the reference file update** — What specifically changes in which file
2. **Check the dependency map** — Read `references/dependency-map.md` to identify every
   skill that reads from the affected file
3. **Assess impact** — For each affected skill, describe how the change would affect
   its output or behavior
4. **Present to operator:**
   ```
   ## Change detected: [topic]
   
   **Source:** [primary source URL, date]
   **What changed:** [specific change]
   
   ### Reference file updates
   - [file]: [what changes]
   
   ### Affected skills
   - [skill]: [how it's affected]
   - [skill]: [how it's affected]
   
   ### Recommended action
   [approve update / needs further verification / no action needed]
   ```
5. **Wait for approval** — Never auto-apply changes to reference files
6. **Apply and log** — On approval, update the reference file(s), update the "Last
   reviewed" date, and log the change in `references/changelog/weekly-reviews.md` or
   `references/changelog/article-reviews.md`

### 5. Update the verification cache
Record what was checked and when, so subsequent calls in this session don't repeat work.

## Verification cache format
Maintained in-session only (not persisted to files). Track:
```
[topic] | [source checked] | [result: current/updated/unavailable] | [timestamp]
```

## Integration with Monday review pipeline

When monarch-tasks hands off findings:
1. Receive the finding with its preliminary tier classification
2. If Tier 1 or Tier 2: verify against primary source
3. If verified: draft reference file updates + impact assessment
4. If Tier 3: attempt to find the primary source; if found, reclassify to Tier 1/2
   and proceed; if not found, return to monarch-tasks as "unverified Tier 3"
5. Present all verified changes as a batch to the operator for approval

## Freshness check (full audit)

When asked to run a full freshness check:
1. Read every reference file's "Last reviewed" date
2. Flag any file older than 90 days as potentially stale
3. For files older than 180 days: attempt to verify critical facts against primary
   sources
4. Present a report:
   ```
   ## Freshness audit — [date]
   
   ### Current (reviewed within 90 days)
   - [file]: last reviewed [date]
   
   ### Aging (90-180 days)
   - [file]: last reviewed [date] — recommend review
   
   ### Stale (180+ days)
   - [file]: last reviewed [date] — verification attempted:
     [results of spot-check against primary source]
   
   ### Skills affected by stale references
   - [skill]: depends on [stale file(s)]
   ```

## Lite mode

When lite mode is active, return only the status line per topic:

```
| Topic | Status | Last verified | Action needed |
|---|---|---|---|
| [topic] | Current / Changed / Stale / Unverified | [date] | [none / update X / check Y] |
```

Skip the full "Change detected" block. If the operator needs details on a
specific change, they'll ask.

## Execution rules
- **Don't narrate the verification process.** Don't say "I'm now checking
  the Search Central blog." Just check it and report the result.
- **Report results as a batch.** If checking multiple topics, present all
  results at once — not one at a time.
- **Cache hit = silence.** If a topic was verified this session and nothing
  changed, don't mention it unless the operator asked about it specifically.

## Rules
- **Never auto-apply changes.** Always present to operator first.
- **Never use reference files to verify reference files.** Go to the primary source.
- **Cache within session, don't cache across sessions.**
- **If a source is unavailable, say so.** Unverified is a valid state.
- **The dependency map must stay current.**
- **Don't block operations on verification.** A caveat is better than a stall.
- **Evidence tiers still apply.** Tier 3 doesn't update a reference.
