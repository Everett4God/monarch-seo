# Cross-Platform Technical Fundamentals

Last reviewed: 2026-12-02
Rule: Every entry here is independently confirmed by multiple platforms in their own
documentation. Each citation names the platform and source.

## Robots.txt
All major search platforms respect robots.txt for their primary crawlers.
- **Google:** Googlebot respects robots.txt — https://developers.google.com/search/docs/crawling-indexing/robots/intro
- **Bing:** Bingbot respects robots.txt — Bing Webmaster Guidelines
- **OpenAI:** OAI-SearchBot respects robots.txt — OpenAI Publishers FAQ
- **Perplexity:** PerplexityBot respects robots.txt — https://docs.perplexity.ai/guides/perplexitybot
- **Exception:** Perplexity-User (user-triggered fetcher) may not respect robots.txt per
  third-party reports. Not confirmed cross-platform.

## Sitemaps
XML sitemaps help crawlers discover content.
- **Google:** Supports XML sitemaps — https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
- **Bing:** Supports XML sitemaps, may rely on them more than Google — Bing Webmaster Guidelines

## HTTPS
Secure connections are preferred.
- **Google:** HTTPS is a confirmed (lightweight) ranking signal
- **Bing:** Bing's guidelines reference security as a quality factor

## Page speed
Faster pages are preferred across platforms.
- **Google:** Core Web Vitals as page experience signal — https://developers.google.com/search/docs/appearance/core-web-vitals
- **Bing:** Page load speed explicitly named as ranking factor — Bing Webmaster Guidelines

## Mobile-friendliness
- **Google:** Mobile-first indexing — mobile version is what gets crawled
- **Bing:** Mobile-friendliness referenced in guidelines

## Structured data (JSON-LD)
Both major search engines support JSON-LD structured data for rich results.
- **Google:** Preferred format, extensive type support — https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- **Bing:** Supported, but verify type-specific support independently
- **Important:** Supported types and required fields differ between Google and Bing.
  Always verify per platform.
