# Google Search Console Best Practices

Last reviewed: 2026-12-02
Sources:
- https://support.google.com/webmasters/answer/17011165
- https://developers.google.com/search/docs/monitor-debug/search-console-start

## Performance report data
- **Impressions:** How often a page appeared in search results (not how many people saw it)
- **Clicks:** How often someone clicked through to the page
- **CTR:** Clicks ÷ impressions (see core SEO concepts for interpretation rules)
- **Average position:** The average ranking position for the query/page combination

### Data caveats
- Data can be delayed 2-3 days
- Anonymized queries (low-volume, privacy-filtered) are excluded from query-level data
  but included in page-level and total data
- This means: query-level totals will be lower than page-level or property-level totals
- Position data is averaged - a page may rank at different positions for the same query
  across different searches

## Filtering
- Regex filtering uses RE2 syntax (see `technical:gsc-regex` skill for full details)
- One regex filter per dimension (queries, pages)
- Case-insensitive matching by default
- Partial match by default - anchor with `^` and `$` for exact matching

## Index Coverage / Pages report
- Shows which pages Google has indexed and any issues found
- Statuses: Valid, Valid with warnings, Excluded, Error
- "Excluded" is not always bad - may be intentional (noindex, canonical to another page)
- Review errors and "Excluded - Crawled, currently not indexed" regularly

## Core updates
- Google recommends waiting at least a full week after a core update completes before
  analyzing performance changes in Search Console
- Source: https://developers.google.com/search/docs/appearance/core-updates

## Generative AI report
- Search Console now includes generative AI performance metrics (as of Dec 2026)
- Includes clicks, impressions, and average CTR for AI features
- Source: https://developers.google.com/search/blog/2026/12/search-generative-ai-insights
