# Google Structured Data

Last reviewed: 2026-12-02
Sources:
- https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
- https://developers.google.com/search/docs/appearance/structured-data/sd-policies

## Overview
Structured data (JSON-LD format preferred by Google) helps Google understand page content
and can enable rich results in search.

## Key principles
- Structured data must accurately represent the page content
- Must follow Google's content policies
- Must follow type-specific guidelines for each schema type
- Google won't show rich results for time-sensitive content that is no longer relevant
- JSON-LD is Google's preferred format (over Microdata or RDFa)

## Supported types with rich results
See `schema-registry.md` for the full living reference of all supported types, their
rich result status, deprecation history, and recommendations.

Google Search gallery: https://developers.google.com/search/docs/appearance/structured-data/search-gallery

## Testing
- Rich Results Test: https://search.google.com/test/rich-results
- Schema Markup Validator: https://validator.schema.org/
- Search Console Rich Results report for monitoring

## Common mistakes
- Marking up content not visible on the page
- Using structured data that doesn't match the page content
- Fabricating reviews or ratings
- Missing required fields for a given type

## Important distinction
Structured data makes pages eligible for rich results — it does not guarantee them.
Google decides whether to display rich results based on quality, relevance, and other
factors.
