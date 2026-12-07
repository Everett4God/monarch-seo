# Firecrawl

Last reviewed: 2026-12-07

## What it provides
- Web scraping with JS rendering
- Clean markdown extraction from any page
- Structured data extraction
- Site crawling with pagination handling
- Dynamic content support (SPAs, infinite scroll)
- Batch URL processing

## Connection methods (in order of preference)

### MCP connector
`firecrawl-mcp` — available via npm. Check Claude Desktop MCP marketplace.

**Setup:**
1. In Claude Desktop, go to Settings → MCP Servers
2. Search for Firecrawl
3. Add and configure with API key

### API
REST API with free and paid tiers.

**Key endpoints:**
- Scrape: `POST https://api.firecrawl.dev/v1/scrape` — single page, returns markdown
- Crawl: `POST https://api.firecrawl.dev/v1/crawl` — multi-page crawl
- Map: `POST https://api.firecrawl.dev/v1/map` — discover all URLs on a site

**Free tier:** Limited scrapes per month. Paid tiers scale with volume.

## Data used by skills
| Skill | Data needed | Method |
|---|---|---|
| page-reader | Rendered page content (backup to Playwright) | Scrape |
| search-status | Fetch primary source pages | Scrape |
| feed-update | Fetch article content | Scrape |
| content-brief | Competitor page content extraction | Scrape |

## Notes
- Returns clean markdown by default — easier for Monarch to process than raw HTML.
- Good for content extraction at scale (many pages, clean text needed).
- Not a replacement for Playwright for visual rendering — use Playwright for
  screenshots, visual audits, and DOM inspection. Use Firecrawl for clean content
  extraction when you need the text, not the layout.
- Handles JS-rendered pages, so it sees content that a simple HTTP fetch would miss.
- Useful as a fallback when Playwright can't access a page (e.g., bot detection).
