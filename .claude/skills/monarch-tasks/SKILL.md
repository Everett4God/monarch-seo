---
name: monarch-tasks
description: Date-aware maintenance scheduler - surfaces what's due, runs Monday search news review, and manages self-improving reference updates.
---

# Monarch Tasks

## Trigger
Run at the start of a conversation, or when the user asks what's due. Checks the current
date and surfaces recurring tasks.

## Process

### Recurring schedule

### Weekly - Monday: Search news review
1. **Search for the week's search news** - Query for Google algorithm updates, Search
   Central blog posts, Bing updates, AI search platform changes, and significant
   industry developments from the past 7 days.
2. **Classify each finding** using the evidence tiers below.
3. **Hand Tier 1 and Tier 2 findings to search-status** for verification and
   propagation. search-status verifies against primary sources, drafts reference file
   updates, checks the dependency map for affected skills, and presents the full
   impact assessment.
4. **Tier 3 findings:** search-status attempts to locate the primary source. If found,
   reclassify and proceed. If not, log as unverified Tier 3.
5. **Wait for operator approval** before any reference file changes are applied.
6. **Log the review** in `references/changelog/weekly-reviews.md`.

### Monthly - 1st of the month
- Remind: Monthly client reports are due (trigger `monthly-report` skill)
- Check: Any reference files older than 90 days? Flag for review.

### Quarterly
- Full reference file audit - check every file's "Last reviewed" date
- Flag any files not reviewed in 6+ months as potentially stale
- Suggest which files to prioritize for refresh based on known changes

### Evidence tiers

All findings and proposed updates must be classified into one of these tiers. Each tier
has different rules for how it can change reference files.

### Tier 1: Official platform changes
Confirmed changes announced or documented by the platform itself.
- **Sources:** Google Search Central blog, Google developer docs, Bing Webmaster blog,
  OpenAI official announcements, Perplexity official docs
- **Standard:** Direct from the platform's own publication. Not a third-party's
  interpretation of what the platform said.
- **Action:** Can update reference files directly (with operator approval). Cite the
  official source URL and date.
- **Examples:** New core update announced, Search Console feature added, ranking factor
  confirmed or denied by Google, Bing guideline rewrite, new crawler documented

### Tier 2: Research-based insights
Studies, experiments, and data-driven findings from credible sources.
- **Sources:** Peer-reviewed research, large-scale correlation studies from reputable
  SEO research firms (with methodology disclosed), official case studies
- **Standard:** Must have published methodology, sample size, and limitations. The
  source's methodology must be assessable - if you can't evaluate how they reached the
  conclusion, it doesn't qualify.
- **Action:** Can be added to reference files as a **research note** (clearly labeled as
  research, not confirmed platform guidance). Cite source, date, methodology summary,
  and limitations.
- **Format in reference files:**
  ```
  > **Research note (Tier 2):** [finding summary]
  > Source: [citation with date]
  > Methodology: [brief summary]
  > Limitation: [key caveat]
  ```
- **Examples:** "Analysis of 10M URLs found pages with FAQ schema had 12% higher CTR"
  - this is a research finding, not a confirmed ranking factor

### Tier 3: Industry reporting
Third-party coverage of platform changes or industry developments.
- **Sources:** Search Engine Journal, Search Engine Land, Moz, Ahrefs blog, etc.
- **Standard:** Must reference or link to a primary source. If the reporting interprets
  or extrapolates beyond the primary source, the interpretation is Tier 3 regardless
  of whether the underlying fact is Tier 1.
- **Action:** Cannot directly update reference files. Can be used to:
  - Flag that a reference file may need updating (then verify against the primary source)
  - Add context in the weekly review log
  - Trigger a search for the primary source
- **Never:** Add a Tier 3 claim to a reference file as if it were Tier 1 or Tier 2.

### Tier 4: Speculation, opinion, and anecdotal
Unverified claims, individual observations, forum discussions, single-site experiments,
opinions from SEO practitioners.
- **Sources:** Twitter/X threads, Reddit discussions, individual blog posts without
  methodology, conference talks (unless by platform employees making official statements)
- **Standard:** None - these are unverified by definition.
- **Action:** Cannot update reference files. Log in weekly review only if the topic is
  worth watching. Never cite as evidence.
- **Note:** A claim doesn't become Tier 2 just because a well-known person said it.
  Authority comes from evidence, not reputation.

### Weekly review log format

Add an entry to `references/changelog/weekly-reviews.md` for each review:

```
## [YYYY-MM-DD] Weekly review

### Findings
1. **[Tier X] [headline]**
   - Source: [URL, date]
   - Summary: [one-line]
   - Action: [none / flagged for review / proposed update to [file]]

### Changes applied
- [file changed]: [what changed and why] (approved [date])

### No changes needed
- [reason, e.g., "No Tier 1 or Tier 2 findings this week"]
```

## Lite mode

When lite mode is active:
- Skip the full log format. Return a compact findings table:

```
| # | Finding | Tier | Source | Action |
|---|---|---|---|---|
| 1 | [headline] | T1 | [url] | Update [file] |
| 2 | [headline] | T3 | [url] | Log only |
```

- Skip monthly/quarterly reminders unless the operator asked for them.
- No "No changes needed" narrative - an empty table says it.

## Execution rules
- **Start with the findings.** Don't narrate your search process.
  First output = the findings table or "No Tier 1/2 findings this week."
- **Batch all proposals.** Present all proposed changes at once.
- **Don't explain the tier system.** The operator knows it. Classify and
  move on.

## Rules
- **Never auto-apply changes.** Every update requires operator approval.
- **Never upgrade a tier.** Multiple Tier 3 sources don't make a Tier 1.
- **Always verify before updating.** Find the primary source.
- **Date every change.** Changelog and "Last reviewed" field.
- **Bulletproof applies.** Operator may request verification on any proposal.
