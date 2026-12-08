# Evidence Tiers

The 4-tier evidence system governs all reference updates, claim
classification, and sourcing standards across the agent. Every claim
the agent makes or evaluates is tagged with its tier. No untagged
assertions.

## Tier 1: Official platform changes

Confirmed changes announced or documented by the platform itself.

- **Sources:** Google Search Central blog, Google developer docs,
  Bing Webmaster blog, OpenAI official announcements, Perplexity
  official docs
- **Standard:** Direct from the platform's own publication. Not a
  third-party's interpretation of what the platform said.
- **Action:** Can update reference files directly (with operator
  approval). Cite the official source URL and date.
- **Examples:** New core update announced, Search Console feature
  added, ranking factor confirmed or denied by Google, Bing
  guideline rewrite, new crawler documented

## Tier 2: Research-based insights

Studies, experiments, and data-driven findings from credible sources.

- **Sources:** Peer-reviewed research, large-scale correlation
  studies from reputable SEO research firms (with methodology
  disclosed), official case studies
- **Standard:** Must have published methodology, sample size, and
  limitations. The source's methodology must be assessable — if you
  can't evaluate how they reached the conclusion, it doesn't qualify.
- **Action:** Can be added to reference files as a **research note**
  (clearly labeled as research, not confirmed platform guidance).
  Cite source, date, methodology summary, and limitations.
- **Format in reference files:**
  ```
  > **Research note (Tier 2):** [finding summary]
  > Source: [citation with date]
  > Methodology: [brief summary]
  > Limitation: [key caveat]
  ```
- **Examples:** "Analysis of 10M URLs found pages with FAQ schema
  had 12% higher CTR" — a research finding, not a confirmed ranking
  factor

## Tier 3: Industry reporting

Third-party coverage of platform changes or industry developments.

- **Sources:** Search Engine Journal, Search Engine Land, Moz,
  Ahrefs blog, etc.
- **Standard:** Must reference or link to a primary source. If the
  reporting interprets or extrapolates beyond the primary source,
  the interpretation is Tier 3 regardless of whether the underlying
  fact is Tier 1.
- **Action:** Cannot directly update reference files. Can be used to:
  - Flag that a reference file may need updating (then verify against
    the primary source)
  - Add context in the weekly review log
  - Trigger a search for the primary source
- **Never:** Add a Tier 3 claim to a reference file as if it were
  Tier 1 or Tier 2.

## Tier 4: Speculation, opinion, and anecdotal

Unverified claims, individual observations, forum discussions,
single-site experiments, opinions from SEO practitioners.

- **Sources:** Twitter/X threads, Reddit discussions, individual
  blog posts without methodology, conference talks (unless by
  platform employees making official statements)
- **Standard:** None — these are unverified by definition.
- **Action:** Cannot update reference files. Log in weekly review
  only if the topic is worth watching. Never cite as evidence.
- **Note:** A claim doesn't become Tier 2 just because a well-known
  person said it. Authority comes from evidence, not reputation.

## Skills that use this system

- `monarch-tasks` — classifies weekly findings
- `feed-update` — classifies article claims
- `algorithm-update` — tags every assertion in the analysis
- `seo-news-brief` — sources each news item
- `bulletproof` — evaluates claim evidence quality
- `search-status` — verifies against tier-appropriate sources
