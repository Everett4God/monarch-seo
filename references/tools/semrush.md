# SEMrush

Last reviewed: 2026-12-02

## What it provides
- Keyword research: volume, difficulty, CPC, SERP features, related keywords
- Position tracking: daily rank monitoring for target keywords
- Competitive analysis: competitor keyword gaps, traffic estimates, backlink comparison
- Backlink audit: link profile, toxic score, referring domains
- Site audit: technical SEO issues, crawl errors
- Content audit: content performance analysis
- On-page SEO checker: page-level optimization recommendations
- Traffic analytics: estimated traffic data for any domain

## Connection methods (in order of preference)

### MCP connector
Official remote MCP server: `https://mcp.semrush.com/v2/mcp` (OAuth). Calls use API units,
so the account needs a plan with units.

**Setup steps:**
1. Claude Code: run `claude mcp add semrush https://mcp.semrush.com/v2/mcp -t http`, then `/mcp` in a
   session and authenticate with your Semrush account.
2. Claude Desktop: add a custom connector with the same URL and sign in.
3. Verify by asking Monarch to pull a test keyword.

### SEMrush API
SEMrush has a comprehensive API (requires Business or higher plan).
- API docs: https://developer.semrush.com/api/
- API key required
- Usage is metered by API units

### Manual export
If neither MCP nor API is available:

**Keyword overview export:**
1. Go to Keyword Overview
2. Enter keyword(s)
3. Set target market/database
4. Click Export → CSV

**Position tracking export:**
1. Go to Position Tracking → select project
2. Set date range
3. Click Export → CSV or PDF
4. For comparison data: use the Overview or Rankings tab, set comparison dates

**Domain overview / competitive analysis export:**
1. Go to Domain Overview or Keyword Gap
2. Enter domains to compare
3. Click Export → CSV

**Backlink export:**
1. Go to Backlink Analytics or Backlink Audit
2. Enter domain
3. Click Export → CSV

**Site audit export:**
1. Go to Site Audit → select project
2. Click Export → PDF or CSV
3. For specific issues: filter by category, then export

## Data used by skills
| Skill | Data needed | Typical source |
|---|---|---|
| serp-analysis | Keyword volume, difficulty, SERP features | Keyword Overview |
| content-brief | Related keywords, questions, keyword clusters | Keyword Magic Tool, Topic Research |
| content-gap | Competitor keyword gaps | Keyword Gap tool |
| cannibalization-audit | Keywords where multiple URLs rank | Position Tracking |
| monthly-report | Position tracking changes, visibility index | Position Tracking |
| technical-audit | Site audit issues | Site Audit |
| internal-linking | Internal link data, site structure | Site Audit, Backlink Analytics |

## Notes
- SEMrush data is estimated, not measured (unlike GSC which is actual Google data)
- Never present SEMrush traffic estimates as actual traffic numbers
- Keyword difficulty scores are SEMrush's proprietary metric, not a Google metric
- Search volume numbers are estimates based on clickstream data - treat as directional
- When SEMrush data and GSC data conflict, GSC is authoritative for Google performance
