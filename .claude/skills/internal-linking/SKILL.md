---
name: internal-linking
description: Analyze on-page content and identify natural insertion points for internal links to other pages on the site. Produces specific anchor text and copy edits - not a list of pages to link, but exact placements in existing sentences. Usually runs alongside on-page content optimization, not standalone.
---

# Internal Linking

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: the site's pages through page-reader or a crawl export, keyword map.

Reads existing page content and identifies where internal links can
be added naturally - in context, with real anchor text, in existing
sentences or with minor copy edits. The output is a set of specific
link placements an editor can implement without rewriting the page.

This is not a topical cluster map or a site architecture audit. It's
a practical tool: "on this page, in this sentence, link these words
to this URL."

## Trigger

- "Find internal linking opportunities on [URL/page group]"
- "Where can we add internal links on these pages?"
- "Internal linking audit for [section/site]"
- Usually called during on-page optimization alongside
  title-meta-optimizer or content work

## Inputs

**Required:**
- Target page(s) - the pages receiving the new links (URL list,
  crawl export, or "all pages in /blog/")
- Site content inventory - the skill needs to know what other pages
  exist to link TO. Sources (best to worst):
  1. Screaming Frog crawl export (all URLs with titles, H1s, word
     count - the full picture)
  2. XML sitemap (URLs and page structure, no content detail)
  3. Manual list of key pages to link to
  4. Live crawl via Playwright (limited to what's reachable)

**Strongly recommended:**
- On-page content of target pages (via page-reader, crawl export
  with body text, or pasted content)
- Keyword mapping (which keywords → which pages) - prevents linking
  a phrase to the wrong destination
- Existing internal link data (from SF crawl export) - avoids
  recommending links that already exist

**Optional:**
- GSC data (which queries each page ranks for - helps match anchor
  text to ranking terms)
- Content briefs or topic clusters (if the team has them - shows
  intended relationships between pages)

## Process

### Part A: Build the link target inventory

Before analyzing any page content, build a map of what can be
linked TO. This is the destination catalog.

**A1. Catalog all linkable pages**

From the crawl export, sitemap, or manual list:

```
| URL | Title | H1 | Primary topic | Target keywords |
|---|---|---|---|---|
| [url] | [title] | [h1] | [inferred from title/H1/URL] | [from mapping, or inferred] |
```

If keyword mapping is provided, use it. If not, infer the primary
topic from the title, H1, and URL path. This inference is
approximate - flag it as such.

**A2. Group by topic cluster**

Group pages by topic affinity:
- Pages sharing a URL path prefix (/blog/seo/, /services/analytics/)
- Pages targeting related keywords
- Pages with overlapping title/H1 terms

These clusters define which pages are natural link partners. A blog
post about "technical SEO" should link to other technical SEO pages,
the technical audit service page, and the technical SEO tools page -
not the company about page.

**A3. Map existing internal links**

If crawl data with internal link information is available:

```
For each target page:
  → Which pages already link to it? (inbound)
  → Which pages does it already link to? (outbound)
  → Flag pages in the same cluster with zero links between them
```

This prevents recommending links that already exist.

---

### Part B: Analyze content and find insertion points

For each target page, read the full content and identify where
internal links fit naturally.

**B1. Read the page content**

Use page-reader or the provided content. Extract:
- Full body text with paragraph/section structure
- Existing internal links (anchor text + destination)
- Existing external links
- Heading structure (H2s and H3s - section topics)

**B2. Identify linkable phrases**

Scan the content for phrases that match or closely relate to a
page in the destination catalog. A linkable phrase is:

- **A topic mention** - the content mentions a topic that another
  page covers in depth. "We also conduct technical audits to
  identify..." → link "technical audits" to the technical audit
  service page.
- **A keyword match** - a phrase in the content matches a target
  keyword for another page. "Improving your page speed can..." →
  link "page speed" to the Core Web Vitals guide.
- **A natural reference** - the content references a concept,
  service, or resource that exists as its own page. "Our team
  handles everything from content strategy to..." → link "content
  strategy" to the content strategy page.
- **A related how-to** - the content mentions a task or process
  that another page explains. "Before migrating your site..." →
  link "migrating your site" to the site migration guide.

**What is NOT a linkable phrase:**
- Forcing a keyword into a sentence where it doesn't exist
- Linking generic words ("click here", "learn more", "this page")
- Linking the same destination more than once per page (first
  mention only)
- Linking inside headings (keep headings clean)
- Linking to the page itself
- Linking to pages outside the site (that's a different task)

**B3. Evaluate each candidate link**

For each linkable phrase, check:

```
1. Does the phrase appear naturally in the existing sentence?
   → YES: use it as-is for anchor text
   → NO: can a minor copy edit make it natural?
     → YES: draft the edit
     → NO: skip - don't force it

2. Does the destination page actually cover what the anchor implies?
   → YES: proceed
   → NO: skip - a misleading internal link is worse than none

3. Does this link already exist on the page?
   → YES: skip
   → NO: proceed

4. Is the anchor text descriptive (not generic)?
   → YES: proceed
   → NO: can the sentence be lightly edited to make it descriptive?
     → YES: draft the edit
     → NO: skip

5. Is this link contextually relevant to the surrounding paragraph?
   → YES: proceed
   → NO: skip - links should serve the reader, not just SEO
```

**B4. Draft the placements**

For each approved link, produce:

```
**Link [n]**
Page: [target page URL]
Location: [section heading or paragraph identifier]
Original text: "[the sentence as it currently reads]"
Linked text: "[the sentence with anchor text marked: **anchor text** → destination URL]"
Copy edit: [none / minor - describe what changed and why]
Anchor text: [the linked phrase]
Destination: [URL]
Why: [one sentence - why this link is relevant here]
```

If a copy edit is needed, keep it minimal:
- Reword to introduce a natural keyword/topic mention
- Never change the meaning of the sentence
- Never add a sentence just to place a link
- The edit should read as an improvement even without the link

---

## Output format

**Full mode:**

```
## Internal Linking Opportunities: [page/group]

**Pages analyzed:** [count]
**Link targets in catalog:** [count]
**Opportunities found:** [count]
**Existing links preserved:** [count already linked, skipped]

---

### [Page URL]

**Current internal links:** [count] outbound
**Opportunities found:** [count]

#### Link 1
**Section:** [heading]
**Original:** "[sentence]"
**With link:** "[sentence with **anchor** → URL]"
**Edit:** [none / description of copy change]
**Why:** [relevance]

#### Link 2
...

---

### [Next page URL]
...

---

## Summary

| Page | Current links | New opportunities | Priority |
|---|---|---|---|
| [url] | [n] outbound | [n] | [High/Med/Low] |

## Cluster gaps
Pages in the same topic cluster with zero links between them:
- [url A] ↔ [url B] - [shared topic, no connection]
```

**Lite mode:**

```
| Page | Section | Anchor text | Destination | Edit needed? |
|---|---|---|---|---|
| [url] | [heading] | [phrase] | [url] | [no / yes: brief] |
```

No original/linked text comparison. No "why." Just the placements.

## Execution rules
- **Build the destination catalog first.** Don't start reading pages
  until you know what's available to link to.
- **Don't recommend links you haven't verified.** Every destination
  must exist in the catalog. Every anchor must appear (or naturally
  fit) in the content.
- **Don't list every possible link.** Prioritize by relevance and
  impact. 5 strong, natural links per page beats 20 forced ones.
  Cap at 8-10 recommendations per page unless the page is very long.
- **Don't describe what internal linking is.** The operator knows.
  Deliver the placements.
- **Show the sentence, not just the anchor.** The editor needs to see
  the link in context to judge whether it's natural. The
  original → linked comparison is the deliverable.

## Rules
- **Natural above all.** If a link feels forced, it is forced. Skip
  it. The reader's experience matters more than link count.
- **First mention only.** Link a destination once per page - the
  first natural mention. Repeating the same link is stuffing.
- **Descriptive anchor text.** "Technical SEO audit" is good. "Click
  here" is bad. "Here" is worse. The anchor should describe the
  destination.
- **Don't link in headings.** Keep H1-H6 clean. Links go in body
  text.
- **Context matters.** A link in a paragraph about site speed should
  go to a page about site speed, not a loosely related page about
  "web performance." Match the context, not just the keyword.
- **Respect existing links.** If the page already links to a
  destination, don't recommend it again. If the page has a healthy
  internal link count, focus on quality gaps rather than adding more.
- **Copy edits must improve the sentence.** A rewording to fit a
  link that makes the sentence worse is not worth the link. The
  edit should read better than the original even without the link.
- **Template pages need care.** If the target pages are templated
  (product pages, location pages), recommendations need to work
  across the template, not just one instance. Flag when a
  recommendation is instance-specific vs. template-wide.
- **Check style-feedback.md.** Writing preferences apply to any
  copy edits proposed.
