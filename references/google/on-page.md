# Google On-Page SEO

Last reviewed: 2026-12-02
Sources:
- https://developers.google.com/search/docs/appearance/title-link
- https://developers.google.com/search/docs/appearance/snippet
- https://developers.google.com/search/docs/appearance/google-images

## Title tags
- Google may rewrite displayed titles - the `<title>` element is a strong signal but
  not guaranteed to display as-is
- Best practices:
  - Every page should have a unique `<title>` element
  - Titles should be descriptive and concise
  - Avoid keyword stuffing in titles
  - Avoid boilerplate or vague titles
- Source: https://developers.google.com/search/docs/appearance/title-link

## Meta descriptions
- Google may generate its own snippet from page content rather than using the meta
  description
- Meta descriptions are NOT a ranking factor (confirmed by Google)
- They influence CTR when displayed - treat as ad copy for search results
- Best practices:
  - Unique description per page
  - Accurately summarize the page content
  - Include relevant keywords naturally (they appear bold when matching the query)
- Source: https://developers.google.com/search/docs/appearance/snippet

## Headings
- Use headings to structure content hierarchically (H1 → H2 → H3)
- Google uses headings to understand page structure and content hierarchy
- One H1 per page is convention, not a strict rule
- Heading text helps Google understand section topics

## Internal links
- Internal links help Google discover and understand pages
- Anchor text of internal links signals what the target page is about
- Descriptive anchor text is preferred over generic ("click here")
- Source: https://developers.google.com/search/docs/crawling-indexing/links-crawlable

## Images
- Use descriptive alt text - it helps Google understand the image and is used for
  Google Images ranking
- Use descriptive filenames (not IMG_001.jpg)
- Support standard image formats
- Source: https://developers.google.com/search/docs/appearance/google-images

## URL structure
- Google recommends simple, descriptive URLs
- Use hyphens to separate words
- Avoid excessively long URLs or unnecessary parameters
- URL structure is a minor ranking signal at best - don't obsess over it
