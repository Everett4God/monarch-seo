# Ahrefs

Last reviewed: 2026-12-07

## What it provides
- Keyword research: volume, difficulty, CPC, SERP overview, related keywords
- Rank tracking: daily/weekly position monitoring
- Backlink analysis: referring domains, anchor text, new/lost links, DR
- Content explorer: find top-performing content by topic
- Site audit: technical SEO issues, crawl data
- Competitive analysis: keyword gap, content gap, backlink gap

## Connection methods (in order of preference)

### MCP connector
Official remote MCP server: `https://api.ahrefs.com/mcp/mcp` (OAuth or API key; calls use
API units). Claude Code: `claude mcp add --transport http ahrefs https://api.ahrefs.com/mcp/mcp`,
then `/mcp` to authenticate. Claude Desktop: available in Claude's connector directory.

### API
Ahrefs API v3 (available on higher-tier plans - Lite and above).
Key endpoints: Site Explorer, Keywords Explorer, Backlinks.
See https://docs.ahrefs.com for API documentation.

### Manual export
Any report in Ahrefs → Export button (CSV format).

**Common exports:**
- **Organic keywords:** Site Explorer → Organic keywords → Export
- **Backlink profile:** Site Explorer → Backlinks → Export
- **Keyword ideas:** Keywords Explorer → enter seed → Matching terms → Export
- **Content gap:** Site Explorer → Content gap → enter competitors → Export
- **Rank tracking:** Rank Tracker → Overview → Export

## Data used by skills
| Skill | Data needed | Export |
|---|---|---|
| content-brief | Keyword data, SERP overview, related terms | Keywords Explorer export |
| content-gap | Keyword gap vs. competitors | Content gap export |
| serp-analysis | SERP features, keyword difficulty | Keywords Explorer |
| monthly-report | Rank tracking data, backlink trends | Rank Tracker + Backlinks |
| cannibalization-audit | Organic keyword overlap between pages | Organic keywords export |
| internal-linking | Top pages, referring domains per page | Site Explorer |

## Notes
- Alternative to SEMrush. Use whichever the team subscribes to.
- Don't mix Ahrefs and SEMrush data for the same metric in a report - their
  estimation methodologies differ.
- Ahrefs Domain Rating (DR) and SEMrush Authority Score are not comparable.
- Free Ahrefs Webmaster Tools provides limited site audit and backlink data for
  verified sites.
