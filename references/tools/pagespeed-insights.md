# PageSpeed Insights / Lighthouse

Last reviewed: 2026-12-07

## What it provides
- Core Web Vitals: LCP (Largest Contentful Paint), INP (Interaction to Next Paint),
  CLS (Cumulative Layout Shift)
- Performance score: 0-100 Lighthouse performance rating
- Field data: real user data from Chrome UX Report (CrUX) - 28-day rolling average
- Lab data: simulated Lighthouse test results
- Accessibility score and audit
- SEO audit checklist (basic)
- Best practices audit

## Connection methods (in order of preference)

### API (free)
PageSpeed Insights API - free, no auth required for basic use. API key
recommended for higher rate limits.

**Endpoint:**
`https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url={url}&strategy={mobile|desktop}`

**Parameters:**
- `url` - page to test (required)
- `strategy` - `mobile` or `desktop` (default: mobile)
- `category` - `performance`, `accessibility`, `seo`, `best-practices` (can pass multiple)
- `key` - API key (optional, increases rate limits)

### MCP connector
No official Google MCP server. Community servers exist (for example
`pagespeed-insights-mcp`); the free API above covers most needs.

### Manual
Run at pagespeed.web.dev - results include a shareable URL.

**For batch testing:** Chrome UX Report (CrUX) API provides origin-level and
URL-level field data for sites with sufficient traffic:
`https://chromeuxreport.googleapis.com/v1/records:queryRecord`

## Data used by skills
| Skill | Data needed | Source |
|---|---|---|
| technical-audit | CWV scores, performance issues, audit results | Full PSI run |
| monthly-report | CWV trends, performance score changes | PSI API (mobile + desktop) |
| page-reader | Performance indicators, render timing | Lab data |

## Notes
- **Field data > lab data for reporting.** Field data reflects real user experience;
  lab data is a simulated test. Always prefer field data when available and label
  which is which.
- Field data requires the page/origin to have sufficient Chrome traffic. New or
  low-traffic pages may only have lab data.
- Always test both mobile and desktop - scores often differ significantly.
- CrUX data updates monthly. The API returns a 28-day rolling window.
- INP replaced FID (First Input Delay) as a Core Web Vital in March 2024.
