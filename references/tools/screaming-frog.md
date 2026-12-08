# Screaming Frog SEO Spider

Last reviewed: 2026-12-02

## What it provides
- Site crawl data: all URLs, status codes, response times
- Technical issues: broken links, redirect chains/loops, duplicate content
- On-page elements: titles, metas, headings, word count, images
- Structured data: schema validation and extraction
- Sitemaps: generation and validation
- Rendering: JavaScript rendering comparison
- Custom extraction: pull any element from crawled pages
- Crawl comparison: diff between two crawls

## Connection methods (in order of preference)

### MCP connector
Screaming Frog shipped an official MCP in SEO Spider v24 (~29 tools, streamable HTTP
and STDIO modes). Enable it in SEO Spider's settings under the MCP section.

**Community alternative:** `screaming-frog-mcp` on PyPI (bzsasson/screaming-frog-mcp
on GitHub - 99 stars, actively maintained as of late 2026). MIT licensed, headless and
CLI-based. Install: `pip install screaming-frog-mcp`

### CLI (headless crawls)
Screaming Frog supports headless CLI mode for automated crawls and exports. Requires a
paid license and the GUI to be closed.

```
screamingfrogseospider --crawl https://example.com \
  --export-tabs "Internal:All,Response Codes:All" \
  --output-folder /path/to/output
```

### Manual export (standard workflow)

**Full crawl export:**
1. Open Screaming Frog
2. Enter the URL to crawl and start the crawl
3. Wait for completion
4. File → Export → choose format (CSV recommended for Monarch)
5. Or export specific tabs: Internal, External, Response Codes, Page Titles, etc.

**Filtered export:**
1. Complete a crawl
2. Use the filter dropdown on any tab (e.g., "Client Error 4xx" on Response Codes)
3. Export the filtered view

**Crawl comparison:**
1. File → Crawls → select two saved crawls
2. Review the comparison report
3. Export the diff

**Common exports for SEO work:**
- **All URLs with status codes:** Internal tab → Export
- **Redirect chains:** Response Codes tab → filter "Redirection 3xx" → Export
- **Missing titles/metas:** Page Titles or Meta Description tab → filter "Missing" → Export
- **Images missing alt text:** Images tab → filter "Missing Alt Text" → Export
- **Duplicate content:** URL tab or Content tab → filter "Duplicate" → Export
- **Broken links:** Response Codes tab → filter "Client Error 4xx" → Export

**Crawl file for reuse:**
1. File → Save → saves as .seospider file
2. Can be reopened later without re-crawling

## Data used by skills
| Skill | Data needed | Export |
|---|---|---|
| technical-audit | Full crawl data, status codes, redirects, CWV | Full crawl export |
| redirect-mapper | Current URL inventory, redirect chains | Internal tab + Response Codes |
| cannibalization-audit | Duplicate/near-duplicate content | Content tab, duplicate filter |
| schema-generator | Current structured data on pages | Structured Data tab |
| internal-linking | Internal link graph, anchor text | Internal tab, inlinks |

## Notes
- Screaming Frog crawl data is a snapshot - it shows the site at the time of crawl
- Large sites may need the paid version (free is limited to 500 URLs)
- Crawl configuration matters: check whether JS rendering is enabled, what user agent is
  set, and whether robots.txt is respected or ignored
- Always note crawl date when referencing Screaming Frog data in reports
- Screaming Frog can integrate with GSC and GA4 APIs to pull data into the crawl - if
  this is configured, the exports will be richer
