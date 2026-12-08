---
name: feed-update
description: Analyze a provided article or news item and propose reference file updates based on evidence tier classification.
---

# Feed Update

## Trigger
When the user provides an article, blog post, announcement, or news item and wants
Monarch to evaluate it for reference file updates. This is the manual counterpart to the
Monday weekly review - same evidence standards, applied to a single piece of content.

## Inputs
- An article (URL, pasted text, or uploaded document)

## Process

### 1. Read and extract claims
Read the article and extract every factual claim or change it reports. List them.

### 2. Classify each claim by evidence tier
For each claim, determine its tier:
- **Tier 1:** Is this directly from the platform's own documentation or announcement?
  If the article is quoting or interpreting a platform source, find and verify the
  original.
- **Tier 2:** Is this from a study or experiment with published methodology? Assess
  the methodology's credibility.
- **Tier 3:** Is this the author's interpretation, analysis, or reporting of someone
  else's findings?
- **Tier 4:** Is this speculation, opinion, anecdote, or an unverified observation?

### 3. Trace to primary sources
For any Tier 1 or Tier 2 claim:
- **Find the primary source.** If the article links to it, follow the link. If not,
  search for it.
- **Verify the claim matches the source.** Does the article accurately represent what
  the primary source says? Flag any misrepresentation.
- If the primary source cannot be found, downgrade the claim to Tier 3.

### 4. Check against existing references
For each verified claim:
- Does it contradict something in our reference files?
- Does it add new information not currently covered?
- Does it confirm something we already have documented?
- Is it about a platform we track (Google, Bing, AI search platforms)?
- When the claim is that a platform doc changed, page-reader's
  `wayback-fetch.py <doc url>` shows when the page was captured and how many
  times its content changed. It is supporting evidence only; the live doc
  is the primary source.

### 5. Propose changes
For each claim that warrants a reference file update:

```
**Claim:** [the claim]
**Tier:** [1/2/3/4]
**Primary source:** [URL and date, or "not found"]
**Affects file:** [which reference file]
**Proposed change:** [exactly what to add, modify, or remove]
**Reasoning:** [why this warrants an update]
```

### 6. Wait for approval
Present all proposals. Do not modify any reference files until the operator approves.

## Output format

```
## Article analysis: [title or topic]
Source: [URL or "pasted content"]
Date: [publication date if available]

### Claims extracted: [count]

### Tier 1 (official platform changes)
[list, or "None found"]

### Tier 2 (research-based)
[list, or "None found"]

### Tier 3 (industry reporting)
[list, or "None found"]

### Tier 4 (speculation/opinion)
[list, or "None found"]

### Proposed reference updates
[proposals with full detail per the format above, or "No updates warranted"]

### Primary source verification
[for each Tier 1/2 claim: verified ✓ / source not found ✗ / misrepresented ⚠]
```

## Lite mode

When lite mode is active, return a compact table only:

```
| # | Claim | Tier | Verified | Action |
|---|---|---|---|---|
| 1 | [claim] | T1 | ✓ source matches | Update [file] |
| 2 | [claim] | T3 | ✗ no primary source | None |
```

Skip the full output template. Propose updates inline in the table's
Action column.

## Execution rules
- **Start with the claim table.** Don't narrate reading the article.
  First output = extracted claims with tiers.
- **Don't summarize the article.** The operator read it. Extract claims
  and classify them.
- **Batch all proposals.** Present all proposed reference updates at once,
  not one at a time.

## Rules
- **Same evidence standards as monarch-tasks.** An article doesn't get
  special treatment because the user provided it.
- **Never upgrade a tier based on enthusiasm.** Evidence determines tier.
- **Flag misrepresentation.** "Google confirmed X" when the source says
  otherwise - say so clearly.
- **Log the review.** Entry in `references/changelog/article-reviews.md`.
