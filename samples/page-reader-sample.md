# Page Reader - Sample

## Input
> "Look at https://freshtrail.example.com/hiking-boots"

## Expected output (abbreviated)

### Page analysis: https://freshtrail.example.com/hiking-boots

**Method:** Playwright (headless Chromium)
**Analyzed:** 2026-12-07

### Rendering summary
- **JS-dependent content:** ~35% - product reviews and pricing are loaded via
  JavaScript after initial render
- **Bot visibility risk:** Medium - reviews and pricing may not be visible to
  crawlers that don't render JS
- **Mobile rendering:** Verified - layout adapts, no horizontal scroll

### SEO elements (as rendered)
| Element | Value | Source vs. rendered |
|---|---|---|
| Title | (missing) | Same - missing in both |
| Meta description | (missing) | Same - missing in both |
| Canonical | https://freshtrail.example.com/hiking-boots | Same |
| H1 | "Best Hiking Boots 2027" | Same |
| Robots | index, follow | Same |

### Structured data
- No JSON-LD found in source or rendered DOM
- Opportunity: Product schema with AggregateRating (reviews are present on page)

### Bot vs. user gaps
1. **Product reviews (Medium risk):** 14 reviews loaded via JS API call. Bots
   that don't render JS see zero reviews. Googlebot renders JS, but older/AI
   crawlers may not.
2. **Pricing (Medium risk):** Price ($129.99) injected by JS. Source HTML shows
   a loading placeholder.

### Recommendations
1. Add a title tag (critical - see screaming-frog-reader findings)
2. Add Product + AggregateRating schema (→ schema-generator)
3. Consider server-side rendering for reviews and pricing to ensure all
   crawlers see the content
