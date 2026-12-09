---
name: content-brief
description: Produce a writer-ready content brief from a target keyword or topic. Analyzes search intent, reads top-ranking competitor pages, builds a full outline with section-level guidance, and defines what "done" looks like - so a writer with no SEO knowledge produces something that ranks on the first draft.
---

# Content Brief

## Data check (runs first)
Before the first step, run the data check in CLAUDE.md: check what's reachable
for the data below (MCP, then API, then browser, then an export), say in one
line what you're working from, and name the source of every number in the
output. End the deliverable with its "Data sources" line.

Data this skill uses: Semrush or Ahrefs keyword data, top ranking pages through page-reader, the site's keyword map and crawl.

Build a brief that a writer can follow to produce a piece that ranks
without needing SEO knowledge themselves. All the SEO thinking happens
here - the writer just writes.

## Trigger

- "Write a content brief for [keyword/topic]"
- "Brief me on [topic] - I need to write a piece"
- "Create a brief for [URL to rewrite/expand]"
- "We need content for [keyword] - start with the brief"
- Following a content-gap recommendation: "Build the brief for that
  first gap"

## Inputs

**Required:**
- Target keyword or topic

**Strongly recommended:**
- Keyword mapping (prevents the brief from drifting into another
  page's territory)
- Site crawl or sitemap (needed to recommend internal links and
  check for cannibalization risk)

**Optional:**
- Content-gap output (if the brief is for a gap already identified -
  skip the competitor analysis that was already done)
- Specific competitor URLs to analyze (instead of searching)
- Existing page URL (if rewriting or expanding rather than creating)
- Audience context ("this is for CTOs" / "beginner-friendly")
- Business context ("we sell [product], this supports that")

## Process

### Part A: Research (mechanical data collection)

**A1. Define the target**

```
Primary keyword: [keyword]
Search volume: [from operator or tool data - never invented]
Intent: [informational / commercial / transactional]
Content type needed: [blog post / guide / landing page / comparison /
  how-to / resource hub / tool page]
```

If intent or content type is ambiguous, determine it from the SERP
in A2. Don't guess - let the ranking pages tell you what Google
wants.

**A2. Analyze top-ranking pages**

Read the top 3-5 ranking pages for the target keyword using
page-reader. For each, extract:

```
| # | URL | Content type | Word count | H2 count | Schema | Unique element |
|---|---|---|---|---|---|---|
| 1 | [url] | [type] | [n] | [n] | [types] | [what sets it apart] |
```

Then extract the structural pattern across all of them:

**Common sections** - H2/H3 topics that appear in 3+ of the top 5:
```
- [topic] - appears in [n]/5 pages
- [topic] - appears in [n]/5 pages
```

**Gaps** - topics that none or few cover but the searcher likely
wants:
```
- [topic] - [why the searcher would want this]
```

**Unique elements** - things only 1-2 pages have that give them an
edge:
```
- [element] on [url] - [why it helps]
```

**A3. Check for cannibalization risk**

If a site crawl or keyword mapping is available:
- Does the site already have a page targeting this keyword or a
  close variant?
- If yes: flag it. The brief may need to be a rewrite of that page,
  not a new one. Or the new page needs clear intent differentiation.

```
Cannibalization check:
- Existing page: [URL or "none"]
- Risk: [none / low - different intent / high - same intent, needs
  consolidation decision]
```

If high risk: stop and flag to the operator. Don't write a brief
that creates a cannibalization problem.

**A4. Identify internal linking targets**

From the site crawl or sitemap, find pages that should be linked
from this content:
```
- [URL] - link when mentioning [topic/phrase]
- [URL] - link when mentioning [topic/phrase]
```

Cap at 5-8. These go into the brief as requirements, not
suggestions.

---

### Part B: Build the brief (structured output)

Assemble the research into a writer-ready document.

**B1. Brief header**

```
## Content Brief: [descriptive title for the piece]

**Target keyword:** [keyword]
**Search volume:** [MSV, or "not provided" - never invented]
**Intent:** [what the searcher wants to accomplish]
**Content type:** [blog post / guide / comparison / how-to / etc.]
**Target word count:** [range based on competitor average, e.g.
  "1,800-2,200 words"]
**Audience:** [who is reading this and what do they know]
```

**B2. What this piece needs to accomplish**

2-3 sentences: what the reader should know, believe, or do after
reading. This is the brief's north star - every section should serve
this goal.

```
**Goal:** [what the piece accomplishes for the reader]
**Success looks like:** [the reader can now X / understands Y /
  takes action Z]
```

**B3. Outline with section guidance**

The core deliverable. Each section gets:

```
### [H2: Section title]

**Purpose:** [what this section does for the reader - one sentence]
**Cover:**
- [specific point to include]
- [specific point to include]
- [specific point to include]
**Don't cover:** [scope boundary - what belongs in a different
  section or page]
**Approx. length:** [word count range for this section]
**Notes:** [any writer guidance - tone shift, data to include,
  example type to use]
```

Build the outline from:
1. Common sections from competitor analysis (the table stakes -
   must include)
2. Gap sections (the differentiator - what competitors miss)
3. Logical flow for the reader (not just what competitors do, but
   what order makes sense)

**B4. Differentiator**

What makes this piece worth ranking over what's already there.
Not "be more comprehensive" - specific:

```
**Differentiator:**
- [specific angle, element, or depth no competitor has]
- [specific data, comparison, or tool competitors don't include]
```

This is the reason to publish. If there's no differentiator, say
so - the operator may decide the piece isn't worth writing.

**B5. SEO requirements**

```
**SEO requirements:**
- **Title tag:** [suggested title, under 60 chars]
- **Meta description:** [suggested, under 155 chars]
- **H1:** [suggested, can differ from title tag]
- **Primary keyword placement:** title, H1, first 100 words, one H2
- **Secondary keywords:** [3-5 related terms to include naturally -
  not a density target, just "mention these where relevant"]
- **Internal links (required):**
  - "[anchor text]" → [URL]
  - "[anchor text]" → [URL]
- **Schema recommendation:** [Article / HowTo / FAQ / none -
  with reason]
- **Images:** [n] minimum, [specific suggestions if applicable -
  "comparison table as image", "process diagram", "screenshot of X"]
```

**B6. What NOT to write**

Scope boundaries - these prevent the writer from drifting into topics
that belong on other pages or that dilute the piece:

```
**Out of scope:**
- [topic] - covered by [other page URL or "planned separate piece"]
- [topic] - too tangential, would dilute focus
- [topic] - different intent than this piece serves
```

**B7. Reference material**

Links or notes for the writer:

```
**References:**
- [competitor URL] - good example of [specific thing]
- [internal resource] - use for [data/context]
- [source] - cite for [claim/statistic]
```

---

## Output format

**Full mode:** The complete brief as structured above (B1-B7). This
is the deliverable - ready to hand to a writer.

**Lite mode:**

```
**Brief:** [title] | **Keyword:** [kw] | **Type:** [content type] | **Words:** [target]

**Outline:**
1. [H2] - [one-line purpose] ([word count])
2. [H2] - [one-line purpose] ([word count])
3. [H2] - [one-line purpose] ([word count])

**Differentiator:** [one sentence]
**Internal links:** [n] required
**Schema:** [type]
**Out of scope:** [list]
```

No section-level guidance, no references. Expand on request.

## Execution rules
- **Start with the competitor analysis.** Don't outline the brief
  before you know what's already ranking.
- **Don't write the content.** This is a brief, not a draft. Give
  the writer enough to write well, not so much that there's nothing
  left to write.
- **Don't pad the outline with obvious sections.** "Introduction"
  and "Conclusion" are assumed. Don't waste brief space on "write an
  introduction that introduces the topic."
- **Don't list 20 secondary keywords.** 3-5 that matter. The writer
  won't use 20 naturally and shouldn't try.
- **One outline per brief.** Don't present "Option A or Option B."
  Make the call on structure. If genuinely uncertain between two
  content types, say why and present both with a recommendation.

## Rules
- **Never invent search volume.** If the operator didn't provide MSV
  and no tool data is available, write "not provided."
- **The outline is the deliverable.** Section-level guidance is what
  makes a brief useful. A list of H2s without purpose/coverage notes
  is a table of contents, not a brief.
- **Check for cannibalization before writing.** A brief that creates
  a competing page is worse than no brief. Flag the risk.
- **Internal links are requirements, not suggestions.** The writer
  must include them. Put them in the SEO requirements section with
  specific anchor text.
- **Don't recommend keyword density targets.** "Include naturally"
  is the only density instruction. A specific percentage is outdated
  advice.
- **Differentiator is mandatory.** If you can't identify what makes
  this piece worth publishing over what exists, say so. The operator
  decides whether to proceed.
- **Blueprint wins.** If the team has a brief template via
  template-learn, follow it instead of the built-in structure.
  Fill the template's fields with the research from Part A.
- **Check style-feedback.md.** Writing preferences apply to the
  brief's own prose (section descriptions, notes to the writer).
