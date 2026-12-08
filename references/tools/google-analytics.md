# Google Analytics (GA4)

Last reviewed: 2026-12-02

## What it provides
- Traffic data: sessions, users, pageviews by channel, source/medium, campaign
- User behavior: engagement rate, time on page, bounce rate, scroll depth
- Conversions: goal completions, ecommerce transactions, conversion rate
- Audience: demographics, devices, locations
- Landing page performance: which pages drive traffic and conversions
- Channel attribution: how different channels contribute to conversions

## Connection methods (in order of preference)

### MCP connector
Google's official, read-only server: `analytics-mcp` (github.com/googleanalytics/google-analytics-mcp).
Needs Python 3.10+ with pipx or uv, a Google Cloud project with the Analytics Admin and
Data APIs enabled, Viewer access to the property, and Application Default Credentials.
Guide: https://developers.google.com/analytics/devguides/MCP

**Setup steps:**
1. Claude Code: after the credentials setup, run `claude mcp add analytics-mcp -- pipx run analytics-mcp`.
2. Claude Desktop: add the same command as a local MCP server in the app's MCP config.
3. Verify by asking Monarch to pull a test metric.

### Google Analytics Data API
GA4 has a reporting API for programmatic access.
- API docs: https://developers.google.com/analytics/devguides/reporting/data/v1
- Requires OAuth2 authentication
- Quota limits apply

### Manual export
If neither MCP nor API is available:

**Standard report export:**
1. Go to https://analytics.google.com
2. Select the property
3. Navigate to the report needed (Traffic acquisition, Pages, etc.)
4. Set date range and comparison period
5. Apply any filters or segments
6. Click Share → Download file → CSV or PDF

**Exploration export:**
1. Go to Explore → select or create an exploration
2. Configure dimensions, metrics, filters
3. Click Export → CSV or Google Sheets

**Looker Studio (for existing dashboards):**
1. Open the Looker Studio dashboard
2. Click Share → Download report → PDF
3. Or export individual tables as CSV

## Data used by skills
| Skill | Data needed | Typical source |
|---|---|---|
| monthly-report | Organic traffic, conversions, landing page performance | Traffic acquisition, Pages report |
| template-learn | All metrics used in existing reports (report data pipeline) | Various reports |
| content-gap | Landing page performance to identify underperforming content | Pages report |
| seo-report | Channel performance, YoY comparisons | Traffic acquisition |

## Notes
- GA4 is session-based and event-based - understand which model a metric uses
- Organic search data in GA4 is less granular than GSC (most keywords show as "not provided")
- For keyword-level data, always use GSC, not GA4
- GA4 sampling kicks in on large date ranges or complex segments - note when data is sampled
- Attribution models affect conversion credit - confirm which model the client uses
- GA4 data and GSC data may not match exactly due to different measurement methodologies
