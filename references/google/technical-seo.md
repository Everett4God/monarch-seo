# Google Technical SEO

Last reviewed: 2026-12-02
Source: https://developers.google.com/search/docs/essentials/technical
Additional: https://developers.google.com/search/docs/crawling-indexing

## Technical requirements (from Search Essentials)
Google states the technical bar is low - most sites pass without changes. The specifics
are on the technical requirements page linked above.

## Key technical areas

### Crawling & indexing
- Make links crawlable (standard `<a href>` tags)
- Use sitemaps to help Google discover content
- Robots.txt controls what Googlebot can crawl
- Meta robots / X-Robots-Tag controls what gets indexed
- Canonical tags signal the preferred version of duplicate pages
- Source: https://developers.google.com/search/docs/crawling-indexing

### JavaScript SEO
- Google renders JavaScript but with delays - content in JS takes longer to index
- Use server-side rendering or dynamic rendering for critical content
- Source: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics

### Core Web Vitals
- Part of Google's page experience signals
- Three metrics: LCP (Largest Contentful Paint), INP (Interaction to Next Paint),
  CLS (Cumulative Layout Shift)
- Thresholds (as of current):
  - LCP: Good ≤ 2.5s, Needs Improvement ≤ 4.0s, Poor > 4.0s
  - INP: Good ≤ 200ms, Needs Improvement ≤ 500ms, Poor > 500ms
  - CLS: Good ≤ 0.1, Needs Improvement ≤ 0.25, Poor > 0.25
- Page experience is a tiebreaker, not a dominant ranking factor
- Source: https://developers.google.com/search/docs/appearance/core-web-vitals

### HTTPS
- Google confirms HTTPS as a ranking signal (lightweight)
- Source: Google Search Central documentation

### Mobile-friendliness
- Google uses mobile-first indexing - the mobile version is what gets crawled and indexed
- Source: https://developers.google.com/search/docs/crawling-indexing/mobile/mobile-sites-mobile-first-indexing

## Gaps
- [ ] Full technical requirements page content (not fetched - reference the URL directly)
- [ ] Specific crawl budget guidance (linked from docs but not extracted here)
