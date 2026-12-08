---
name: page-reader
description: Visual page analysis — renders pages in a real browser to see what users see, catches JS-rendered content, identifies bot vs. user rendering gaps, and performs SEO-focused page inspection. Called by other skills when a page needs to be viewed.
---

# Page Reader

## Purpose
This skill is the eyes of the Monarch system. It renders pages in a real browser the
way a user would see them — not just source HTML. It catches JavaScript-rendered
content, layout issues, rendering differences between what bots see and what users see,
and performs SEO-focused visual inspection.

No other skill should independently inspect page rendering. They call page-reader
instead.

## When to use

### Called by other skills
- **schema-generator** — Audit existing schema on a live page
- **technical-audit** — Inspect rendering, CWV indicators, mobile layout, interstitials
- **content-brief** — Analyze competitor pages for layout, content structure, SERP
  feature targeting
- **serp-analysis** — View actual SERP results for a query
- **title-meta-optimizer** — See how current titles/descriptions render in the browser
- **cannibalization-audit** — Compare page layouts and content overlap visually
- **monthly-report / report-setup** — View dashboards, pull visual context

### Called directly by operator
- "Look at [URL]"
- "What does this page look like?"
- "Check if [URL] renders correctly"
- "Compare what Google sees vs. what users see on [URL]"
- "Is there JS-rendered content on this page?"

## Connectors used
- **Playwright** (bundled) — default for headless rendering, screenshots, DOM reading
- **Built-in browser** (Claude Desktop) — preferred for interactive visual inspection
- **Firecrawl** (optional) — backup for content extraction when other methods fail
- **PageSpeed Insights API** (optional) — for CWV and performance data alongside
  visual inspection

See `CONNECTORS.md` for setup. If a key connector is missing, recommend it and fall
back to the next available method.

## Browser / rendering tool detection

Page-reader uses whatever rendering tools are available, in this order:

1. **Playwright** (bundled) — default for batch work. Headless Chromium, renders JS,
   takes screenshots, reads full DOM. Look for Playwright MCP tools.
2. **Built-in browser** (Claude Desktop) — preferred for interactive inspection.
   Renders JS, takes screenshots, reads rendered DOM. Look for
   `mcp__Claude_Browser__*` or `mcp__remote-devices__Claude_Browser__*` tools.
3. **Claude in Chrome** — alternative. Same capabilities through the Chrome extension.
   Look for `mcp__claude-in-chrome__*` tools.
4. **Firecrawl** — content extraction fallback. Returns clean markdown with JS
   rendering but no screenshots or visual layout.
5. **No rendering available** — last resort. Fetch raw HTML only. Flag everything that
   cannot be verified without rendering:
   - JS-rendered content (unknown)
   - Visual layout (unknown)
   - Above-the-fold content (unknown)
   - Interstitials/popups (unknown)
   - CWV visual indicators (unknown)

Always state which method was used. Never claim visual verification when only source
HTML or markdown extraction was available.

## Process

### 1. Open the page
- Use the built-in browser or Chrome extension to navigate to the URL
- Wait for full page load (including JS execution)
- Note any redirects that occurred during load

### 2. Rendered DOM analysis
Read the rendered DOM (not source HTML) for:

**SEO fundamentals:**
- `<title>` tag — as rendered, not just in source
- Meta description — as rendered
- Canonical URL — check for conflicts between source and rendered
- Robots directives — meta robots, X-Robots-Tag
- Hreflang tags — present and correctly implemented
- Heading hierarchy — H1 through H6, in order, checking for gaps or misuse

**Structured data:**
- JSON-LD blocks in the rendered DOM
- Compare against source HTML — is schema injected by JS?
- Validate types against the schema registry

**Content:**
- Main content area identification
- Word count of rendered vs. source content
- Images: alt text, lazy loading, srcset
- Internal links: anchor text, destination, nofollow
- External links: anchor text, destination, nofollow/sponsored/ugc

### 3. Visual inspection
Take a screenshot and analyze:

**Layout and UX:**
- Above-the-fold content — what's visible without scrolling
- Mobile viewport rendering (if testable)
- Interstitials, popups, cookie banners — do they block content?
- Navigation structure — is it accessible, logical?
- Ad placement — does it push content below the fold?

**Content rendering:**
- Is all content visible or is some hidden (tabs, accordions, expandable)?
- Are images loading? Are they appropriately sized?
- Are there empty containers where JS content should be?
- Does text render correctly (font loading, encoding issues)?

**Performance indicators:**
- Large layout shifts visible (content jumping)
- Slow-loading elements (placeholder spinners, skeleton screens still showing)
- Render-blocking elements visible (flash of unstyled content)

### 4. Bot vs. user rendering comparison
This is the critical differentiator. Check for:

**JS-dependent content:**
- Content present in rendered DOM but absent from source HTML = JS-rendered
- Flag: "This content is only visible after JavaScript execution. Bots that
  don't render JS (some AI crawlers, older bots) will miss it."
- Quantify: what percentage of the main content is JS-dependent?

**Cloaking detection:**
- Does the page serve different content based on user agent? (Note: we can only
  flag suspicion, not confirm without testing multiple user agents)
- Are there signs of conditional rendering (user-agent checks in source)?

**Dynamic rendering indicators:**
- Is the site using a dynamic rendering solution? (pre-rendered HTML for bots,
  JS app for users)
- Check for `<meta name="fragment" content="!">` or similar signals
- Check for server-side rendering (SSR) vs. client-side rendering (CSR) indicators

**Content accessibility to crawlers:**
- Infinite scroll content — does it have crawlable pagination links?
- Tab/accordion content — is it in the DOM even when visually hidden?
- Modal/overlay content — is it in the source or injected on interaction?
- Lazy-loaded images — do they have proper `<noscript>` fallbacks?

### 5. Compile findings

Report format:
```
## Page analysis: [URL]

**Method:** [Built-in browser / Chrome extension / HTML only (no rendering)]
**Analyzed:** [date]

### Rendering summary
- **JS-dependent content:** [percentage or "none detected"]
- **Bot visibility risk:** [Low / Medium / High] — [explanation]
- **Mobile rendering:** [verified / not tested]

### SEO elements (as rendered)
| Element | Value | Source vs. rendered |
|---|---|---|
| Title | [title] | [same / differs — explain] |
| Meta description | [desc] | [same / differs] |
| Canonical | [url] | [same / differs] |
| H1 | [h1] | [same / differs] |
| Robots | [directives] | [same / differs] |

### Structured data
- [types found, validity notes, JS-injected or in source]

### Content
- **Word count:** [rendered] ([source-only count] in source HTML)
- **Images:** [count] ([count with alt text], [count lazy-loaded])
- **Internal links:** [count]
- **External links:** [count]

### Visual findings
- [above-the-fold observations]
- [interstitial/popup notes]
- [layout issues]

### Bot vs. user gaps
[Each gap identified with severity and recommendation]

### Recommendations
[Prioritized list of issues to fix, referencing the relevant Monarch skills]
```

## Lite mode

When lite mode is active, return only the SEO elements table and a
one-line rendering summary. Skip visual findings, bot vs. user gap
analysis, and recommendations unless the calling skill specifically
needs them.

```
**Method:** [method] | **JS content:** [%/none] | **Bot risk:** [L/M/H]

| Element | Value |
|---|---|
| Title | [title] |
| Description | [desc] |
| Canonical | [url] |
| H1 | [h1] |
| Robots | [directives] |
| Schema | [types or "none"] |
| Word count | [n] |
```

## Execution rules
- **Return data, not narrative.** The calling skill needs the SEO
  elements, not a story about the page. Fill the table, note the
  exceptions, done.
- **Don't describe what you see.** "Full-width hero image with
  parallax effect" is irrelevant unless it causes a rendering gap.
  Report what matters to SEO.
- **Don't recommend unless asked.** When called by another skill,
  page-reader provides data. The calling skill makes recommendations.
  When called directly by the operator, include recommendations.

## Rules
- **Always state the method.** "HTML only — visual rendering not
  verified" when no browser is available.
- **Never claim visual verification without a browser.**
- **Rendered DOM is truth.** When source and rendered differ, report rendered.
- **Don't guess at JS behavior.** No browser = "potentially JS-rendered."
- **Screenshots are evidence.** Reference them in findings.
- **Respect the page.** No paywalls, login walls, or age gates without asking.
- **One page at a time.** Don't batch unless asked.
- **Flag rendering for search-status.** CSR, dynamic rendering → flag it.
