---
name: feed-update
description: Analyze a provided article or news item and propose reference file updates based on evidence tier classification.
---

# Feed Update

## When to use
When the user provides an article, blog post, announcement, or news item and wants
Monarch to evaluate it for reference file updates. This is the manual counterpart to the
Monday weekly review — same evidence standards, applied to a single piece of content.

## Required input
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

## Rules
- **Same evidence standards as monarch-tasks.** The tiers are the same. The rules are
  the same. An article does not get special treatment because the user provided it.
- **Never upgrade a tier based on the user's enthusiasm.** If the user is excited about
  an article, evaluate it the same way. The evidence determines the tier, not the
  user's interest.
- **Flag misrepresentation.** If the article claims "Google confirmed X" but the Google
  source says something different, say so clearly. This is a common pattern in SEO
  coverage.
- **Log the review.** Add an entry to `references/changelog/article-reviews.md` with
  the article title, date reviewed, claims found, and actions taken.
