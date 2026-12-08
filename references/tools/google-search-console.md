# Google Search Console

Last reviewed: 2026-12-02

## What it provides
- Search performance: queries, pages, clicks, impressions, CTR, average position
- Index coverage: which pages are indexed, errors, exclusions
- Core Web Vitals: field data for LCP, INP, CLS
- Sitemaps: submission status and errors
- Manual actions: any penalties applied
- Links: internal and external link reports
- Rich results: structured data validation and performance

## Connection methods (in order of preference)

### MCP connector
No official Google MCP server. Community servers exist on GitHub and PyPI; review one
before installing it.

**Setup steps:**
1. Claude Code: `claude mcp add gsc -- <the server's start command>`, then `/mcp` to check it.
2. Claude Desktop: add it as a local MCP server in the app's MCP config.
3. Authenticate with the Google account that has access to the property, then verify by
   asking Monarch to pull a test query.

### Google Search Console API
If no MCP is available, the API can be called directly.
- API docs: https://developers.google.com/webmaster-tools/v1/searchanalytics/query
- Requires OAuth2 authentication
- Rate limits apply

### Manual export
If neither MCP nor API is available:

**Performance report export:**
1. Go to https://search.google.com/search-console
2. Select the property
3. Click Performance → Search results
4. Set date range to the target period
5. Apply any filters needed (see `gsc-regex` skill for regex filters)
6. Click Export → Download CSV or Google Sheets
7. Provide the file to Monarch

**Index coverage export:**
1. Go to Pages report in Search Console
2. Filter by status as needed
3. Export the table

## Data used by skills
| Skill | Data needed | Typical filters |
|---|---|---|
| monthly-report | Performance data (clicks, impressions, CTR, position) | Date range, brand/non-brand, page groups |
| serp-analysis | Query performance data | Specific keywords or keyword groups |
| cannibalization-audit | Query + page combinations | Queries where multiple pages rank |
| technical-audit | Index coverage, CWV, manual actions | Property-wide |
| content-gap | Query data for opportunity analysis | Non-brand, low-position queries |

## Notes
- Data is delayed 2-3 days from Google
- Anonymized queries excluded from query-level data (see `references/google/search-console.md`)
- Position data is averaged across searches
- Use RE2 regex for filtering (see `gsc-regex` skill)
