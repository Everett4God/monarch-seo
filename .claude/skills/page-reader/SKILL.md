---
name: page-reader
description: Visual page analysis - renders pages in a real browser to see what users see, catches JS-rendered content, identifies bot vs. user rendering gaps, and performs SEO-focused page inspection. Called by other skills when a page needs to be viewed.
---

# Page Reader

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: the live page (Playwright, else a plain fetch), PageSpeed Insights, Chrome UX Report, Wayback Machine.

## Trigger

### Called by other skills
- **schema-generator** - Audit existing schema on a live page
- **technical-audit** - Inspect rendering, CWV indicators, mobile layout, interstitials
- **content-brief** - Analyze competitor pages for layout, content structure, SERP
  feature targeting
- **serp-analysis** - View actual SERP results for a query
- **title-meta-optimizer** - See how current titles/descriptions render in the browser
- **cannibalization-audit** - Compare page layouts and content overlap visually
- **monthly-report / template-learn** - View dashboards, pull visual context

### Called directly by operator
- "Look at [URL]"
- "What does this page look like?"
- "Check if [URL] renders correctly"
- "Compare what Google sees vs. what users see on [URL]"
- "Is there JS-rendered content on this page?"

## Inputs
- **Playwright** (default browser, one-time setup) - default for headless rendering, screenshots, DOM reading
- **Built-in browser** (Claude Desktop) - preferred for interactive visual inspection
- **Firecrawl** (optional) - backup for content extraction when other methods fail
- **PageSpeed Insights API** (optional) - for CWV and performance data alongside
  visual inspection

See `CONNECTORS.md` for setup. If a key connector is missing, recommend it and fall
back to the next available method.

### Browser / rendering tool detection

Page-reader uses whatever rendering tools are available, in this order:

1. **Playwright** (one-time setup) - default for batch work. Headless Chromium, renders JS,
   takes screenshots, reads full DOM. Look for Playwright MCP tools.
2. **Built-in browser** (Claude Desktop) - preferred for interactive inspection.
   Renders JS, takes screenshots, reads rendered DOM. Look for
   `mcp__Claude_Browser__*` or `mcp__remote-devices__Claude_Browser__*` tools.
3. **Claude in Chrome** - alternative. Same capabilities through the Chrome extension.
   Look for `mcp__claude-in-chrome__*` tools.
4. **Firecrawl** - content extraction fallback. Returns clean markdown with JS
   rendering but no screenshots or visual layout.
5. **No rendering available** - last resort. Fetch raw HTML only. Flag everything that
   cannot be verified without rendering:
   - JS-rendered content (unknown)
   - Visual layout (unknown)
   - Above-the-fold content (unknown)
   - Interstitials/popups (unknown)
   - CWV visual indicators (unknown)

Always state which method was used. Never claim visual verification when only source
HTML or markdown extraction was available.

### Helper scripts (run these first)

This skill's `scripts/` folder holds four Python helpers. Each prints a short JSON
summary and saves the complete data to a file named in `full_data_path`. Work from the
summary. Open the file only to cite exact rows or dig deeper. See
`docs/helper-scripts.md` for setup and the output format.

Run them with `python3 -I` (`python -I` on Windows). From a client folder the Monarch
root is `../..`, so the path is `../../.claude/skills/page-reader/scripts/<script>`.

| Script | Use it for | Needs |
|---|---|---|
| `fetch-page.py <url> [--mobile]` | Part A Steps 2 to 4: source vs. rendered title, description, canonical, robots, H1/H2, hreflang, word counts, images, links, schema, framework markers, bot risk | Playwright for the render. Without it the script reads source HTML only and says so |
| `psi-fetch.py <url> [--strategy both]` | Performance score, lab metrics, CrUX field data, top opportunities with exact savings | Nothing. `MONARCH_GOOGLE_KEY` avoids the shared keyless quota |
| `crux-fetch.py <url-or-origin> [--origin]` | Real-user p75 LCP, INP, CLS with good / needs improvement / poor shares | `MONARCH_GOOGLE_KEY` |
| `wayback-fetch.py <url>` | Capture history: first and latest capture, how often the content changed | Nothing |

- `fetch-page.py` is the first choice for Part A Steps 2 to 4 and for lite mode. Its
  `bot_risk` follows the lite mode rules below. It takes no screenshots, so Step 5
  (visual inspection) still needs a browser tool from the list above.
- Use its `method` as the method line, word for word. "Source HTML only" means
  rendering was not verified.
- If this session can't run scripts (a Claude Desktop Project) or a script returns
  an `error`, say so in one line and fall back to the browser tools above.

## Process

The process is split into two parts: a **mechanical extraction** (data
collection - fill the checklist) and a **gap analysis** (reasoning about
what the data means for crawlers). The extraction is structured to be
fast and efficient on any model. The gap analysis is where model
reasoning adds real value.

---

### Part A: Mechanical extraction (checklist - fill every field)

**Step 1. Open the page**
- Navigate to the URL using the best available browser tool
- Wait for full page load (including JS execution)
- Note any redirects that occurred

**Step 2. Fill the SEO elements checklist**

Extract each field from the **rendered DOM** (not source HTML). Fill
every row - no skips, no "see above."

```
| # | Element | Rendered value | In source HTML? | Match? |
|---|---|---|---|---|
| 1 | Title | [verbatim] | [yes/no] | [same/differs] |
| 2 | Meta description | [verbatim] | [yes/no] | [same/differs] |
| 3 | Canonical URL | [verbatim] | [yes/no] | [same/differs] |
| 4 | Robots directives | [verbatim or "none"] | [yes/no] | [same/differs] |
| 5 | H1 | [verbatim] | [yes/no] | [same/differs] |
| 6 | H2s | [count] "[first 3, truncated]" | [yes/no] | [same/differs] |
| 7 | Hreflang | [tags or "none"] | [yes/no] | [same/differs] |
```

**Step 3. Fill the content counts checklist**

```
| Metric | Rendered | Source only | Delta |
|---|---|---|---|
| Word count | [n] | [n] | [n or 0] |
| Images (total) | [n] | | |
| Images with alt text | [n] | | |
| Images lazy-loaded | [n] | | |
| Internal links | [n] | | |
| External links | [n] | | |
| nofollow links | [n] | | |
```

**Step 4. Fill the structured data checklist**

```
| # | Schema type | Method | Valid? | In source? | Notes |
|---|---|---|---|---|---|
| 1 | [type] | JSON-LD / Microdata | [yes/no] | [yes / JS-injected] | [required fields present?] |
```

If no structured data found, write "None detected" - one line.

**Step 5. Fill the visual inspection checklist**

Only report items that are true. Don't describe the page layout -
just flag the SEO-relevant conditions.

```
| # | Check | Result | SEO impact |
|---|---|---|---|
| 1 | Content above the fold? | [yes / partial / no - ads push content down] | [High if no] |
| 2 | Interstitial/popup blocks content? | [yes - type / no] | [Medium if yes] |
| 3 | Mobile viewport renders correctly? | [yes / no - issue / not tested] | [High if no] |
| 4 | Tap targets sized correctly? | [yes / no / not tested] | [Medium if no] |
| 5 | Content in tabs/accordions? | [yes - in DOM / yes - JS-injected / no] | [Medium if JS] |
| 6 | Infinite scroll? | [yes - has pagination links / yes - no links / no] | [High if no links] |
| 7 | Empty JS containers visible? | [yes - count / no] | [High if yes] |
| 8 | Layout shifts visible? | [yes / no / not tested] | [Medium if yes] |
```

That's the end of Part A. If the calling skill only needs data (most
skill calls), stop here and return the checklists. Part B runs when:
- The operator called page-reader directly
- The calling skill specifically requested gap analysis
- Any row in the SEO elements checklist shows "differs" between source
  and rendered
- The word count delta is > 20% of rendered count

---

### Part B: Bot vs. user gap analysis (reasoning - this is where model judgment matters)

This section interprets the data from Part A. It identifies what
crawlers will miss and why it matters. This is not a checklist - it's
analysis.

**What to reason about:**

1. **JS-dependent content.** If the word count delta is significant or
   any SEO element differs between source and rendered:
   - What percentage of main content is JS-dependent?
   - Which bots are affected? (Googlebot renders JS; some AI crawlers,
     older bots, and Bing's crawler may not)
   - Is the JS-dependent content critical (main content, navigation,
     schema) or peripheral (comments, related posts)?

2. **Rendering architecture.** What is the site using?
   - Server-side rendering (SSR) - content in source HTML
   - Client-side rendering (CSR) - content injected by JS
   - Dynamic rendering - different versions for bots vs. users
   - Hybrid - some pages SSR, some CSR
   - Evidence: `<meta name="fragment">`, `__NEXT_DATA__`,
     `window.__INITIAL_STATE__`, framework markers in source

3. **Cloaking signals.** Are there signs the page serves different
   content based on user agent?
   - User-agent detection in source JS
   - Conditional rendering logic
   - Note: suspicion only - confirmation requires multiple UA tests

4. **Crawler accessibility gaps.** For each gap found:
   - What is not accessible to crawlers?
   - What is the SEO impact? (content that crawlers miss doesn't get
     indexed or contribute to ranking signals)
   - What's the fix? (SSR, pre-rendering, `<noscript>` fallbacks,
     crawlable pagination links)

**Output the gap analysis as a prioritized finding list:**

```
### Bot vs. user gaps

| # | Gap | Severity | Impact | Fix |
|---|---|---|---|---|
| 1 | [what's different] | [Critical/High/Medium/Low] | [SEO consequence] | [specific action] |
```

Then one paragraph of synthesis: the overall rendering health of this
page and whether crawlers are getting what they need. This is the one
place where narrative adds value - connecting the dots between the
individual gaps.

## Lite mode

When lite mode is active, run Part A only. Return the SEO elements
checklist and content counts checklist. Skip the visual inspection
checklist and all of Part B. Add a one-line rendering summary:

```
**Method:** [method] | **JS content:** [delta/total = %] | **Bot risk:** [L/M/H]
```

Bot risk rating (mechanical - no reasoning needed):
- **Low:** Word count delta < 5% AND all SEO elements match
- **Medium:** Word count delta 5-20% OR 1-2 SEO elements differ
- **High:** Word count delta > 20% OR title/H1/canonical differs OR
  schema is JS-injected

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
- **Always state the method.** "HTML only - visual rendering not
  verified" when no browser is available.
- **Never claim visual verification without a browser.**
- **Rendered DOM is truth.** When source and rendered differ, report rendered.
- **Don't guess at JS behavior.** No browser = "potentially JS-rendered."
- **Screenshots are evidence.** Reference them in findings.
- **Respect the page.** No paywalls, login walls, or age gates without asking.
- **One page at a time.** Don't batch unless asked.
- **Flag rendering for search-status.** CSR, dynamic rendering → flag it.
