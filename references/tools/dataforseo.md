# DataForSEO

Last reviewed: 2026-12-07

## What it provides
- SERP data: real-time and historical search results for any query/location
- Keyword data: volume, CPC, competition, trends, related keywords
- Backlinks: referring domains, anchors, new/lost links
- On-page analysis: page-level SEO audit
- Google Trends: trend data via API
- Keyword clustering: group keywords by SERP similarity

## Connection methods

### API only (no web UI)
DataForSEO is API-first. All data comes through REST API calls with
pay-per-task pricing.

**Setup:**
1. Create account at dataforseo.com
2. Get API credentials (login + password, used as HTTP Basic Auth)
3. Configure in environment or project settings

**Key endpoints:**
- SERP API: `https://api.dataforseo.com/v3/serp/google/organic/live`
- Keywords Data: `https://api.dataforseo.com/v3/keywords_data/google_ads/search_volume/live`
- Backlinks: `https://api.dataforseo.com/v3/backlinks/summary/live`
- On-Page: `https://api.dataforseo.com/v3/on_page/task_post`

### MCP connector
Official server. Remote: `https://mcp.dataforseo.com/http` (Basic auth). Local:
`npx -y dataforseo-mcp-server` with `DATAFORSEO_USERNAME` and `DATAFORSEO_PASSWORD` set
in your environment. Claude Code: `claude mcp add dataforseo -- npx -y dataforseo-mcp-server`.

## Data used by skills
| Skill | Data needed | Endpoint |
|---|---|---|
| serp-analysis | Live SERP results, SERP features | SERP API |
| content-brief | Keyword volume, related keywords | Keywords Data API |
| content-gap | Keyword data for competitor domains | Keywords Data API |
| monthly-report | Ranking data, keyword trends | SERP API + Keywords Data |

## Notes
- Significantly cheaper than SEMrush or Ahrefs for bulk data pulls.
- Pay-per-task pricing - costs scale with usage, not a flat subscription.
- Best suited for teams comfortable with API configuration or when high-volume
  keyword data is needed.
- Good complement to SEMrush/Ahrefs rather than a full replacement - it lacks
  the web UI for ad-hoc exploration.
