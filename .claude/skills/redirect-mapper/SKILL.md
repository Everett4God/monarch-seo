---
name: redirect-mapper
description: Build a validated redirect map from old URLs to new URLs. Checks for chains, loops, intent mismatches, and orphaned pages. Flags high-value pages needing extra care. Outputs an implementation-ready map - not just old → new, but validated and prioritized.
---

# Redirect Mapper

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: old and new URL lists (crawl, sitemap or export), Search Console and analytics for page value.

Build a redirect map that's ready to implement. Takes old and new
URLs, validates every mapping, catches problems before they go live,
and flags high-value pages that need extra care during migration.

## Trigger

- "Build a redirect map for [migration/restructure]"
- "Map these old URLs to the new ones"
- "We're changing our URL structure - build the redirects"
- "Site migration redirect map for [domain change]"
- Called by technical-audit when redirect issues are found

## Inputs

**Required (at least one):**
- Old URL list (crawl export, sitemap, or manual list)
- New URL list (new sitemap, staging site crawl, or manual list)
- OR: a mapping file (CSV/spreadsheet with old → new columns)

**Strongly recommended:**
- Screaming Frog crawl of old site (gives traffic indicators,
  backlinks, internal link count per URL)
- Screaming Frog crawl of new site (confirms new URLs exist and
  are indexable)
- GA4 traffic data for old URLs (identifies high-traffic pages
  needing careful mapping)
- Backlink data (Ahrefs/SEMrush - identifies pages with external
  authority)

**Optional:**
- Existing redirects already in place (to check for chains)
- Keyword mapping for old and new URLs (validates intent match)
- Staging site access (to verify new URLs are live)

## Process

### Part A: Build the base map (mechanical)

**A1. Catalog old URLs**

From the crawl export, sitemap, or provided list:

```
| Old URL | Title | Status | Traffic | Backlinks | Int. links |
|---|---|---|---|---|---|
| [url] | [title] | [200/301/404/etc.] | [sessions if available] | [n] | [n inbound] |
```

**A2. Catalog new URLs**

```
| New URL | Title | Status | Indexable? |
|---|---|---|---|
| [url] | [title] | [200/etc.] | [yes / no - noindex, canonical elsewhere, etc.] |
```

**A3. Match old to new**

Three matching methods, in priority order:

1. **Explicit mapping** - if the operator provided old → new pairs,
   use them. These override automatic matching.

2. **URL pattern matching** - identify systematic URL changes:
   ```
   Pattern: /blog/{slug} → /resources/articles/{slug}
   Pattern: /services/{name} → /solutions/{name}
   Pattern: /category/{cat}/{slug} → /{cat}/{slug}
   ```
   Pattern rules catch the bulk of redirects in a restructure.
   List each pattern with a count of URLs it matches.

3. **Content/title matching** - for URLs that don't match by pattern,
   match by title similarity or content overlap. Flag these as
   "inferred - verify" since they're less certain.

```
| Old URL | New URL | Match method | Confidence |
|---|---|---|---|
| [url] | [url] | Explicit | High |
| [url] | [url] | Pattern: /blog/ → /resources/ | High |
| [url] | [url] | Title match | Medium - verify |
| [url] | - | No match | - |
```

**A4. Identify unmapped URLs**

Old URLs with no new equivalent:

```
Unmapped old URLs: [count]

| Old URL | Traffic | Backlinks | Recommendation |
|---|---|---|---|
| [url] | [n] | [n] | [redirect to closest match / homepage / let 404] |
```

Decision logic:
- Has traffic or backlinks → must be redirected somewhere. Suggest
  the closest content match on the new site.
- No traffic, no backlinks, thin content → can 404. Note it, don't
  worry about it.
- Category/tag pages → redirect to new equivalent or parent if
  the taxonomy changed.

---

### Part B: Validate the map (mechanical checks)

Run every mapping through these checks before finalizing.

**B1. Chain detection**

```
For each redirect:
  → Does the new URL itself redirect somewhere?
  → If yes: flag as chain. Redirect should point to final destination.

Chains found: [count]
| Old URL | Maps to | Which redirects to | Fix: map directly to |
|---|---|---|---|
| [url] | [url] | [url] | [final destination] |
```

**B2. Loop detection**

```
For each redirect:
  → Follow the chain. Does it ever point back to a URL already
    in the chain?
  → If yes: flag as loop. This will break.

Loops found: [count]
| URLs in loop | [url] → [url] → [url] → [url] (back to start) |
```

**B3. Destination validation**

```
For each redirect:
  → Does the new URL return 200?
  → Is the new URL indexable (no noindex, canonical points to self)?
  → If not: flag. Redirecting to a non-indexable URL wastes the
    redirect's value.

Invalid destinations: [count]
| Old URL | New URL | Issue |
|---|---|---|
| [url] | [url] | [returns 404 / noindexed / canonical to other URL] |
```

**B4. Intent mismatch detection**

```
For each mapping:
  → Does the old page's topic/intent match the new page?
  → A product page redirecting to a blog post = intent mismatch
  → A service page redirecting to the homepage = value loss

Mismatches: [count]
| Old URL | Old type | New URL | New type | Issue |
|---|---|---|---|---|
| [url] | [product page] | [url] | [blog post] | Intent mismatch |
```

**B5. Duplicate destination detection**

```
For each new URL:
  → How many old URLs redirect to it?
  → If many: is that intentional (consolidation) or an error?

Multiple redirects to same destination: [count]
| New URL | Old URLs pointing here | Intentional? |
|---|---|---|
| [url] | [n] old URLs | [yes - consolidation / review - may be error] |
```

---

### Part C: Prioritize and flag (output preparation)

**C1. Flag high-value redirects**

Pages where a broken or wrong redirect costs the most:

```
**High priority (get these right):**
| Old URL | Traffic | Backlinks | Why critical |
|---|---|---|---|
| [url] | [n sessions/mo] | [n] | [top traffic page / major backlink target / key landing page] |
```

**C2. Classify redirect types**

```
| Type | Count | Implementation |
|---|---|---|
| Pattern-based (regex) | [n] | [pattern rule] |
| Individual 301s | [n] | Individual rules |
| Consolidations (many → one) | [n] | Individual rules |
| Let 404 | [n] | No action |
```

---

## Output format

**Full mode:**

```
## Redirect Map: [old site/structure] → [new site/structure]

**Total old URLs:** [n]
**Mapped:** [n] ([n] pattern, [n] explicit, [n] inferred)
**Unmapped:** [n] ([n] redirect to nearest, [n] let 404)

### Validation results
- Chains: [n] found, [n] fixed in map
- Loops: [n] found
- Invalid destinations: [n]
- Intent mismatches: [n]
- Duplicate destinations: [n] (intentional: [n], review: [n])

### High-priority redirects
[High-value table from C1]

### Pattern rules
[For server config - each pattern with example match]
```
# Pattern: /blog/{slug} → /resources/articles/{slug}
# Matches: [n] URLs
# Example: /blog/seo-guide → /resources/articles/seo-guide
RedirectMatch 301 ^/blog/(.*)$ /resources/articles/$1
```

### Individual redirects
[Full mapping table, sorted by traffic/priority]

| Old URL | New URL | Type | Priority | Notes |
|---|---|---|---|---|
| [url] | [url] | 301 | High | [backlinks: n] |

### Unmapped URLs
[Table with recommendations per URL]

### Implementation notes
- [server-specific guidance if known - Apache, Nginx, Cloudflare, etc.]
- [recommended testing process]
- [rollback plan]
```

**Lite mode:**

```
**Mapped:** [n]/[total] | **Patterns:** [n] | **Issues:** [n]

**Patterns:**
- [pattern] → [replacement] ([n] URLs)

**Issues:**
| Type | Count | Action |
|---|---|---|
| Chains | [n] | Fixed in map |
| Mismatches | [n] | Review needed |

**High priority:** [n] redirects flagged - [brief reason]
```

Full map available on request.

## Execution rules
- **Build the map before validating.** Don't check for chains until
  all mappings exist.
- **Pattern rules first, then individuals.** Patterns catch 60-80%
  of redirects in a typical restructure. Don't write 500 individual
  rules when a regex handles 400 of them.
- **Don't map everything to the homepage.** That's not a redirect
  strategy. Every redirect should go to the closest content match.
  Homepage is the last resort for pages with backlinks and no
  content match.
- **Output in a format that can be implemented.** The redirect map
  should be pasteable into server config or a redirect plugin. Not
  just a conceptual mapping.

## Rules
- **301 for permanent moves.** Default to 301 (permanent redirect)
  unless the operator specifies temporary. 302s don't pass full
  link equity.
- **Never redirect to a page that itself redirects.** The map must
  point to final destinations. Chains are a validation failure.
- **High-traffic and high-backlink pages get individual attention.**
  Don't let a pattern rule silently redirect a page with 10K
  monthly sessions to the wrong destination.
- **Intent must match.** A product page redirects to the equivalent
  product page. A blog post redirects to the equivalent content.
  Redirecting a commercial page to an informational page loses
  conversions. Flag every mismatch.
- **Verify destinations exist.** Every new URL in the map must
  return 200 and be indexable. A redirect to a 404 or a noindexed
  page is worse than no redirect.
- **Document the patterns.** When using regex-based redirects, show
  the pattern, what it matches, and an example. The person
  implementing doesn't want to reverse-engineer your regex.
- **Include rollback notes.** Migrations go wrong. The map should
  note what a rollback looks like (remove the redirect rules,
  restore old URLs).
- **Check style-feedback.md.** Writing preferences apply to any
  narrative sections.
