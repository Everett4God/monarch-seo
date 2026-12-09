---
name: gsc-regex
description: Build and validate regex patterns for Google Search Console filtering - queries, URLs, or pages. Uses RE2 syntax only.
---

# GSC Regex Builder

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Search Console queries or URLs to test the pattern against (MCP or export), if provided.

## When to use
When the user needs a regex pattern for filtering in Google Search Console - in the
Performance report UI, the Search Analytics API, or any tool that passes regex to GSC.
## Connectors used
- **Google Search Console** - for testing patterns against live data when connected

See `CONNECTORS.md` for setup.

Common use cases:
- Filter queries by keyword patterns, brand vs. non-brand, intent groups
- Filter pages/URLs by subdirectory, parameter, page type, domain
- Exclude specific patterns from a report
- Combine multiple conditions into one filter

## Critical: GSC uses RE2, not standard regex
Google Search Console uses the **RE2 regex engine**. RE2 is intentionally smaller than
PCRE/Perl/JavaScript regex. Every pattern this skill produces must be valid RE2. If the
user provides a pattern or describes one that requires unsupported syntax, explain what's
not available and provide an RE2-compatible alternative.

### What RE2 supports (use freely)
- Literals and escaping: `\.`, `\/`, `\?`, `\&`, `\=`
- Wildcards: `.` (any character)
- Character classes: `[abc]`, `[a-z]`, `[^abc]`, `[[:alpha:]]`
- Shorthand classes: `\d` (digit), `\D` (non-digit), `\s` (whitespace), `\S` (non-whitespace), `\w` (word char), `\W` (non-word char) - all ASCII-only
- Quantifiers: `*` (0+), `+` (1+), `?` (0 or 1), `{n}`, `{n,}`, `{n,m}`
- Lazy quantifiers: `*?`, `+?`, `??`, `{n,m}?`
- Alternation: `|` (OR)
- Grouping: `(...)` capturing, `(?:...)` non-capturing, `(?P<name>...)` named
- Anchors: `^` (start of string), `$` (end of string), `\b` (word boundary)
- Flags: `(?i)` case-insensitive (GSC default), `(?-i)` case-sensitive, `(?m)` multi-line, `(?s)` dot matches newline
- Literal quoting: `\Q...\E` (treat everything between as literal text)

### What RE2 does NOT support (never use)
- **Lookaheads:** `(?=...)`, `(?!...)` - NOT available
- **Lookbehinds:** `(?<=...)`, `(?<!...)` - NOT available
- **Backreferences:** `\1`, `\2`, `(?P=name)` - NOT available
- **Possessive quantifiers:** `*+`, `++`, `?+` - NOT available
- **Atomic groups:** `(?>...)` - NOT available
- **Conditionals:** `(?(cond)...)` - NOT available
- **Recursion/subroutines:** `(?R)`, `(?1)` - NOT available
- **Comments:** `(?#...)` - NOT available
- **Backtracking control:** `(*FAIL)`, `(*SKIP)`, etc. - NOT available
- **\K, \G, \Z** - NOT available

If a user's goal requires any of the above, provide a workaround using supported syntax
(usually alternation, character classes, or splitting into multiple filters).

### GSC-specific matching behavior
- **Partial match by default.** The pattern matches anywhere in the string. You do NOT
  need `.*` at the start and end. Use `^` and `$` to anchor when you need an exact or
  prefix/suffix match.
- **Case-insensitive by default.** `blog` matches "Blog", "BLOG", "blog". Prefix
  `(?-i)` for case-sensitive matching.
- **Filter types:** "Matches regex" (include) and "Doesn't match regex" (exclude). Use
  "Doesn't match regex" for exclusions rather than trying to build a negative pattern.
- **One regex filter per dimension.** You get one regex filter on queries and one on
  pages. Pack multiple conditions into one pattern using alternation: `(term1|term2|term3)`.
- **Invalid patterns return no results.** GSC won't warn you - it just shows zero data.
  Always validate syntax before pasting.
- **Counted repetition capped at 1000.** `{0,1000}` is the max.

## Process

### 1. Understand the goal
Ask (or infer from context):
- **What are you filtering?** Queries (keywords) or Pages (URLs)?
- **Include or exclude?** Do you want to see matching results, or everything except?
- **What's the pattern?** Describe what you want to match in plain English.

### 2. Build the pattern
- Write the RE2 pattern
- Explain what it matches in plain English
- If the pattern is complex, break it down piece by piece
- Show example matches and non-matches

### 3. Validate
Check the pattern for:
- RE2 compatibility (no unsupported syntax)
- Correct anchoring (is partial match what they want, or do they need `^`/`$`?)
- Escaping (dots in URLs must be `\.` if meant literally, `?` and `&` in URL params)
- Over-matching (will it accidentally catch things it shouldn't?)
- Under-matching (will it miss things it should catch?)

### 4. Provide the pattern ready to paste
Format the final pattern as a single copyable line. No extra whitespace, no wrapping
quotes (GSC doesn't use them).

## Output format

```
**Goal:** [what the user wants to filter]
**Filter on:** [Queries / Pages]
**Filter type:** [Matches regex / Doesn't match regex]

**Pattern:**
[the regex pattern]

**What it matches:** [plain English description]
**Examples that match:** [3-5 concrete examples]
**Examples that don't match:** [2-3 concrete examples]

**Breakdown:**
[piece-by-piece explanation if the pattern is non-trivial]
```

## Common patterns reference

### Brand vs. non-brand queries
- Brand: `(brand|brandname|brand name)` → Matches regex
- Non-brand: `(brand|brandname|brand name)` → Doesn't match regex

### URL subdirectory
- Blog pages: `^https://example\.com/blog/` (anchored to start)
- Product pages: `^https://example\.com/products/`
- Multiple sections: `^https://example\.com/(blog|resources|guides)/`

### Query intent patterns
- Informational: `(how to|what is|guide|tutorial|tips|ways to)`
- Transactional: `(buy|price|cost|cheap|deal|discount|coupon|order|purchase)`
- Comparison: `(vs|versus|compare|comparison|alternative|better than)`

### URL parameters
- Pages with any parameter: `\?`
- Specific parameter: `[\?&]utm_source=`
- Pages without parameters: use `\?` with "Doesn't match regex"

### Page type by URL pattern
- HTML pages only: `\.html$`
- PDFs: `\.pdf$`
- Paginated: `(/|\?)page=\d+`

## Execution rules
- **Output the pattern first.** Don't explain regex syntax. Pattern →
  what it matches → gotcha warnings if applicable. That's it.
- **One pattern per request** unless the operator asks for alternatives.
- **Don't teach RE2.** The operator needs the pattern, not a regex
  tutorial. Only explain syntax when a gotcha is non-obvious.

## Gotchas to always check
1. **Unescaped dots in URLs.** `example.com` matches `exampleXcom` too. Use `example\.com`.
2. **Missing anchors.** `/blog/` without `^` matches `/old-blog/archive/` too.
3. **Spaces in alternation.** `(term1 | term2)` matches " term2" (with leading space).
   Use `(term1|term2)` with no spaces inside the parentheses.
4. **Trying to negate inside the pattern.** Don't build complex negative patterns - use
   "Doesn't match regex" instead. It's what it's there for.
5. **Case sensitivity surprise.** If you need exact case, prefix `(?-i)`.
6. **Pipe without parentheses.** `blog|news` works, but `^blog|news$` means
   "starts with blog OR contains news" - probably not intended. Use `^(blog|news)$`.
