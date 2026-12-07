# References — Best Practices & Standards

This directory contains the best practice reference files that Monarch's skills read from.
They are the source of truth for what "best practice" means in any given context.

## Critical rule: platform-specific, never blended

Best practices are **owned by the platform they come from.** Google's guidelines apply to
Google Search. Bing's apply to Bing. OpenAI's apply to ChatGPT/SearchGPT. They are never
mixed, assumed to transfer, or applied cross-platform without explicit evidence.

When making a recommendation:
- **State which platform it applies to.** "Google recommends..." not "search engines
  recommend..."
- **Don't assume one platform's rules apply to another.** Google's structured data
  guidelines don't automatically apply to Bing's rendering decisions.
- **When practices genuinely overlap**, cite each platform's own documentation separately.
  The overlap goes in `cross-platform/` only when multiple platforms have independently
  confirmed the same standard.

## Directory structure

### `google/`
Sourced from Google Search Central, Google's official blog posts, confirmed Google
employee statements, and Google's developer documentation.
- `search-essentials.md` — Google Search Essentials (formerly Webmaster Guidelines)
- `technical-seo.md` — Crawling, indexing, rendering, Core Web Vitals, page experience
- `content-quality.md` — Helpful content, E-E-A-T alignment, quality guidelines
- `on-page.md` — Titles, metas, headings, images, internal links
- `structured-data.md` — Schema markup, rich result requirements, testing
- `serp-features.md` — Featured snippets, PAA, knowledge panels, AI Overviews
- `search-console.md` — GSC-specific best practices, data interpretation, reporting

### `bing/`
Sourced from Bing Webmaster documentation, Microsoft's official guidance, and confirmed
Bing team statements.
- `webmaster-guidelines.md` — Bing's own webmaster guidelines
- `indexing.md` — Bing-specific crawling, indexing, and submission
- `content.md` — Bing's content quality signals and preferences
- `structured-data.md` — Bing's supported markup and rich result types

### `ai-search/`
Sourced from each AI search product's own documentation and confirmed statements. Each
file names its platform.
- `chatgpt-search.md` — ChatGPT/SearchGPT optimization guidance from OpenAI
- `perplexity.md` — Perplexity-specific guidance
- `google-aio.md` — Google AI Overviews specifically (separate from traditional Search)
- `bing-copilot.md` — Bing Copilot / AI-generated answers

### `cross-platform/`
Standards that multiple platforms have **independently confirmed** in their own
documentation. Each entry cites every platform's source separately.
- `technical-fundamentals.md` — Core technical standards confirmed across platforms
- `content-fundamentals.md` — Content quality principles confirmed across platforms

## Maintenance

- **Date every file.** Each file starts with `Last reviewed: [YYYY-MM-DD]`.
- **Cite every claim.** Every best practice entry includes the source URL and date.
- **Review cadence.** Google files should be reviewed after every major algorithm update
  or Search Central blog post. Other platforms reviewed quarterly or when changes are
  announced.
- **Stale data warning.** Any file not reviewed in 6+ months should be flagged as
  potentially outdated when referenced.
- **Adding new platforms.** Create a new directory. Follow the same structure: official
  sources only, dated, cited.
