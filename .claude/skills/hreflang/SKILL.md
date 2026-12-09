---
name: hreflang
description: International SEO - generate, validate, and implement hreflang tags. Checks for return tags, self-references, valid language-region codes, x-default, and consistency. Recommends implementation method based on CMS and scale.
---

# Hreflang - International SEO

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: crawl export or page-reader for the live tags, Search Console international data.

Generate hreflang tag sets for international/multilingual sites,
validate existing implementations, and recommend the right
implementation method. Handles the most error-prone area of
technical SEO - hreflang tags break silently, and broken hreflang
is worse than no hreflang.

## Trigger

- "Generate hreflang tags for [these URLs/pages]"
- "Validate our hreflang implementation"
- "Set up hreflang for [our international site]"
- "Check our hreflang tags - something seems wrong"
- "We're launching in [new country] - set up the targeting"
- Called by technical-audit when international/hreflang issues
  are found in the crawl

## Inputs

**Required (at least one):**
- URL mapping with language/region targets (spreadsheet, CSV, or
  verbal: "our English site is example.com/en/, French is
  example.com/fr/")
- Existing hreflang tags to validate (from Screaming Frog crawl
  export or page-reader)

**Strongly recommended:**
- Site structure overview: subdirectories (/en/, /fr/) vs.
  subdomains (en.example.com) vs. ccTLDs (example.co.uk)
- CMS and hosting info (determines implementation method)
- Screaming Frog crawl export with hreflang data (best validation
  source - shows all tags across all pages)

**Optional:**
- GSC international targeting settings
- Google Analytics data by region (to verify targeting is working)
- Existing robots.txt and sitemap per language version

## Process

### Part A: Validate and generate (mechanical)

**A1. Map the language-region structure**

Catalog every language/region version of the site:

```
| Language-region | Code | URL pattern | Example URL | Pages |
|---|---|---|---|---|
| English (US) | en-us | example.com/en-us/ | example.com/en-us/about | [n] |
| English (UK) | en-gb | example.com/en-gb/ | example.com/en-gb/about | [n] |
| French | fr | example.com/fr/ | example.com/fr/a-propos | [n] |
| x-default | x-default | example.com/ | example.com/ | 1 |
```

**Validate every language-region code:**
- Language: ISO 639-1 two-letter code (en, fr, de, ja, zh)
- Region (optional): ISO 3166-1 Alpha-2 code (US, GB, FR, DE, JP)
- Combined: `language-region` in lowercase (en-us, fr-fr, de-at)
- **Common errors to catch:**
  - "us" alone - not valid (that's a region, not a language)
  - "en-UK" - wrong case (should be en-gb; UK is not an ISO code)
  - "eng" - wrong (3-letter ISO 639-2, not 639-1)
  - "zh-hans" - script subtags are not standard hreflang (use
    zh for Simplified Chinese targeting China, or zh-tw for Taiwan)

```
Code validation:
| Code provided | Valid? | Issue | Correction |
|---|---|---|---|
| [code] | [yes/no] | [description] | [correct code] |
```

**A2. Validate existing hreflang tags (if present)**

If existing tags are provided (from crawl or page-reader), check
each page for:

```
For each page with hreflang tags:

1. Self-referencing tag present?
   → Every page MUST include an hreflang tag pointing to itself.
   → Missing self-reference = most common hreflang error.

2. Return tags present?
   → If page A links to page B via hreflang, page B MUST link
     back to page A. This must be bidirectional for every pair.
   → Missing return tag = second most common error.

3. x-default present?
   → One page in the set should be x-default (the fallback for
     users not matching any specified language-region).

4. All language versions accounted for?
   → Every page should reference ALL language versions, not just
     some. A page with 5 languages must have 5 hreflang tags
     (including self).

5. Canonical consistency?
   → Canonical tag and hreflang must not conflict. A page with
     a canonical pointing elsewhere should NOT have hreflang tags.

6. URLs match actual pages?
   → Every URL in an hreflang tag must return 200. Hreflang to a
     301, 404, or noindexed page is an error.
```

```
Validation summary:
| Check | Pages checked | Errors | Error rate |
|---|---|---|---|
| Self-referencing | [n] | [n] | [%] |
| Return tags | [n] | [n] | [%] |
| x-default | [n] | [n] | [%] |
| Complete set | [n] | [n] | [%] |
| Canonical conflict | [n] | [n] | [%] |
| URL validity | [n] | [n] | [%] |
```

**A3. Generate hreflang tags**

For each page group (a page and all its language-region
equivalents), generate the complete hreflang tag set:

```html
<!-- Hreflang tags for: /about page -->
<link rel="alternate" hreflang="en-us" href="https://example.com/en-us/about" />
<link rel="alternate" hreflang="en-gb" href="https://example.com/en-gb/about" />
<link rel="alternate" hreflang="fr" href="https://example.com/fr/a-propos" />
<link rel="alternate" hreflang="x-default" href="https://example.com/about" />
```

Every tag set must include:
- Self-referencing tag for the current page
- Tags for every other language version
- x-default tag

---

### Part B: Implementation strategy (reasoning)

**B1. Recommend implementation method**

Three methods exist. Recommend based on the site's setup:

```
| Method | Best for | How it works |
|---|---|---|
| HTML <link> tags | Small-medium sites, any CMS | Tags in <head> of each page |
| HTTP headers | Non-HTML content (PDFs), sites where <head> is restricted | Link: header in HTTP response |
| XML sitemap | Large sites (1000+ pages per language), CMS limitations | Dedicated hreflang sitemap |
```

**Decision factors:**
- **CMS access:** Can the team add tags to `<head>`? Some CMS
  platforms make this hard → sitemap method
- **Scale:** >500 pages per language? HTML tags become maintenance-
  heavy → sitemap method
- **Content types:** PDFs or non-HTML? → HTTP header method
- **Automation:** Can tags be generated dynamically from the URL
  pattern? → HTML with template logic
- **Existing setup:** If they already have a method partially
  working, fix it rather than switching methods

**B2. Assess whether hreflang is the right solution**

Hreflang isn't always needed. Evaluate:

```
Hreflang IS needed when:
- Same content in different languages on the same domain/subdomains
- Same language targeting different regions (en-us vs en-gb)
- Google is showing the wrong language version in results

Hreflang may NOT be needed when:
- Separate ccTLDs (example.com vs example.co.uk) - Google infers
  targeting from the TLD. Hreflang can still help but isn't critical.
- Content is completely different across languages (not translations
  or equivalents) - hreflang connects equivalents, not related content.
- Only one language exists - no hreflang needed. Geotargeting in GSC
  may suffice.
```

**B3. x-default strategy**

Recommend what x-default should point to:

```
Options:
- Language selector page (best if one exists)
- Most common language version (e.g., English for global sites)
- Homepage with auto-redirect based on IP/browser language
  (note: Google doesn't follow redirects for hreflang evaluation,
  so the redirect target must also have hreflang)
```

---

## Output format

**Full mode:**

```
## Hreflang Implementation: [site]

**Languages:** [n]
**URL structure:** [subdirectories / subdomains / ccTLDs]
**Recommended method:** [HTML / HTTP headers / XML sitemap]
**x-default:** [URL]

### Language-region map
[Table from A1]

### Code validation
[Table from A1 - only if errors found]

### Existing tag validation
[Table from A2 - if validating existing tags]
Errors found: [n] across [n] pages

### Error details
[List each error type with affected URLs and the fix]

### Generated tags
[Complete tag sets from A3, grouped by page]

### Implementation guide
**Method:** [chosen method]
**Steps:**
1. [specific step for their CMS/setup]
2. [step]
3. [step]

**Testing:**
- Use Google's Rich Results Test or URL Inspection to verify
- Check GSC International Targeting report after implementation
- Re-crawl with Screaming Frog to validate all return tags

### Notes
[Any caveats, edge cases, or things to monitor]
```

**Lite mode:**

```
**Languages:** [n] | **Method:** [type] | **x-default:** [url]

**Validation:**
| Check | Errors |
|---|---|
| Self-ref | [n] |
| Return tags | [n] |
| x-default | [n] |
| Canonical conflict | [n] |

**Tags:** [generated tag sets, no explanation]
```

## Execution rules
- **Validate codes first.** Don't generate tags with invalid
  language-region codes. Catch errors before producing output.
- **Don't generate partial tag sets.** Every page group gets the
  complete set - all languages plus x-default. A partial set is
  worse than no set.
- **Don't skip return tag validation.** This is the #1 hreflang
  error. If you can't verify return tags (no crawl data), flag it
  as "unverified - must crawl to confirm."
- **Present the tags in copy-paste format.** The implementer needs
  to paste these into the CMS or sitemap. No reformatting needed.

## Rules
- **Language codes are ISO 639-1 only.** Two-letter codes. Not
  three-letter ISO 639-2. Not language names.
- **Region codes are ISO 3166-1 Alpha-2 only.** Two-letter country
  codes. GB not UK. The hreflang spec uses ISO standards, not
  common abbreviations.
- **Self-referencing tags are mandatory.** Every page must include
  an hreflang tag pointing to its own URL. This is not optional -
  Google requires it.
- **Return tags are mandatory.** If page A references page B, page
  B must reference page A. Unidirectional hreflang is ignored by
  Google.
- **x-default should exist.** It tells Google what to show users
  who don't match any specified language-region. Without it, Google
  guesses - and guesses wrong.
- **Canonical and hreflang must agree.** A page whose canonical
  points to a different URL should not have hreflang tags. The
  canonical page should have the hreflang instead.
- **Hreflang URLs must be absolute.** Relative URLs are not valid
  in hreflang tags. Always use full https:// URLs.
- **Don't mix methods.** Pick HTML, HTTP headers, or sitemap - not
  two at once. Mixing creates conflicts.
- **Check style-feedback.md.** Writing preferences apply to any
  narrative sections.
