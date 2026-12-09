---
name: unslopify
description: Strip AI slop, filler, inaccuracies, and formatting bloat from existing deliverables. Returns clean output + change summary + flagged inaccuracies with proof.
---

# Unslopify

## Trigger
- **Every deliverable, automatically.** The delivery check in CLAUDE.md runs this
  skill on each draft before it's shown: the fact check first, then the cuts.
  In that mode, apply the fixes to the draft, skip the change summary, and
  report only the inaccuracies corrected, for the check block.
- "Unslopify this"
- "Clean this up"
- "This is sloppy - fix it"
- "Someone sent me this - make it not terrible"
- When handed any deliverable that reads like AI filler, overproduced fluff, or
  lazy padding

## Inputs
Anything with words in it:
- Pasted text
- Uploaded document (DOCX, PDF, PPTX, MD)
- Email body
- Slide content
- Report draft
- Strategy document
- Brief, proposal, or recommendation
- A live page's copy: run page-reader's `fetch-page.py <url>` and work from
  the page text in its `full_data_path` file (`rendered.extraction.text`, or
  `source.extraction.text` when there was no render)

## Process

### Pass 1: Accuracy check
Before touching the writing, check the facts. This comes first because rewriting
an inaccurate claim just makes it sound more credible.

**Check every factual claim:**
- Statistics, percentages, metrics - are they real? Are they current?
- Platform behavior claims ("Google does X") - verify against references or
  primary sources via search-status
- Dates and timelines - are they correct?
- Cause-and-effect claims ("X led to Y") - is there evidence?
- Best practice assertions - per which platform? Says who?

**For each inaccuracy found, build a flag:**
```
### Inaccuracy: [short description]

**Original claim:** "[exact quote from the document]"
**Problem:** [what's wrong with it]
**Evidence:** [the actual fact, with source and date]
**Source:** [URL or reference]
```

Don't fix inaccuracies silently. They go in the flagged section so the operator
can follow up with whoever wrote it.

### Pass 2: Content slop removal
Strip everything that doesn't carry information.

**Filler paragraphs:**
- Opening paragraphs that set the stage without saying anything
- "As we all know..." / "In today's..." / "It's no secret that..." openers
- Closing paragraphs that just restate what was already said
- Transitional paragraphs that exist only to connect sections ("Now let's turn
  our attention to...")

**Hedge stacking:**
- "This could potentially help to somewhat improve" → state the expected outcome
  or flag the uncertainty honestly
- "It's important to consider that there may be factors that could influence..." →
  name the factors or cut it

**Circular content:**
- Paragraphs that restate the section heading as a sentence
- "Analysis" sections that describe what an analysis would look like instead of
  doing it
- Recommendations that restate the finding ("Since traffic dropped, we recommend
  improving traffic")

**Padding:**
- Three sentences where one carries the point - keep the one
- Bullet lists that say the same thing five ways - keep the strongest version
- Executive summaries that are just the document compressed - rewrite as actual
  takeaways

**Empty authority:**
- "Best practice suggests..." (whose? which platform?)
- "Studies show..." (which studies? link them or cut it)
- "Experts recommend..." (which experts?)
- "It is widely known that..." (then prove it or cut it)

### Pass 3: Language cleanup
Apply the writing-style skill's anti-AI rules to what remains:
- Replace flagged words (leverage → use, utilize → use, etc.)
- Kill flagged phrases ("It's important to note...")
- Break mirror structure (not every paragraph the same shape)
- Fix transition word stacking (Additionally, Furthermore, Moreover...)
- Remove unnecessary superlatives and qualifiers

### Pass 4: Format cleanup
Strip formatting that decorates instead of communicates.

- **Over-bolding:** Remove bold from anything that isn't genuinely important
- **Gratuitous lists:** Convert bullet-ified paragraphs back to narrative when
  that's what they actually are
- **Header bloat:** Remove headers on sections too short to need them
- **Decorative elements:** Flag stock imagery references, meaningless icons,
  color-for-color's-sake
- **Structural padding:** Empty sections, placeholder sections ("Further analysis
  to come"), sections with one sentence

### Pass 5: Reconstruct
Rebuild the document from what survived:
- Preserve the original structure where it makes sense
- Collapse sections that are now too thin after slop removal
- Ensure the document still flows - removing filler can create jumps
- Keep the original author's voice where it exists underneath the slop
- Don't over-Monarch it - this is their deliverable cleaned up, not rewritten
  in Monarch's voice

## Output format

Two sections, always in this order:

### 1. Clean version
The rebuilt document. Ready to use. No tracked changes, no comments, no markup.
Just the clean deliverable.

### 2. Change summary + flags

```
## What changed

### Removed ([X] items)
- [brief description of each significant cut and why]

### Rewritten ([X] items)
- [what was rewritten and why - "hedge-stacked recommendation → direct statement"]

### Restructured
- [any sections merged, reordered, or collapsed, and why]

### Formatting cleaned
- [formatting changes - "removed 23 unnecessary bold phrases", etc.]

---

## Flagged inaccuracies ([X] items)

These need follow-up with the author. Each claim below is incorrect or unverifiable.

### 1. [short description]
**Original claim:** "[exact quote]"
**Problem:** [what's wrong]
**Evidence:** [the actual fact]
**Source:** [URL or reference, with date]

### 2. [short description]
...
```

## Lite mode

When lite mode is active, skip the change summary. Deliver:
1. Clean version only (no tracked-changes narrative)
2. Flagged inaccuracies table (compact):

```
| # | Original claim | Problem | Correct fact |
|---|---|---|---|
| 1 | "[quote]" | [wrong because] | [actual fact + source] |
```

Inaccuracy flags are never skipped, even in lite mode.

## Execution rules
- **Start with the clean version.** Don't narrate what you're about to
  do. First output = the cleaned document.
- **Don't list every filler word you removed.** The change summary names
  the significant cuts (sections removed, claims rewritten). It doesn't
  itemize "removed 'Furthermore' on line 12."
- **Don't explain what slop is.** The operator knows. Just fix it.
- **One pass through the document.** Don't describe passes 1-5 to the
  operator. They see the result, not the process.

## Rules
- **Accuracy flags are non-negotiable.** Every factual claim gets checked.
- **Never fix inaccuracies silently.** They go in the flagged section with proof.
- **Preserve the author's actual voice.** Clean the filler, don't replace their style.
- **Don't add content.** Note what's missing in the summary - don't insert it.
- **Keep the structure unless it's broken.** Only restructure when slop removal
  leaves gaps.
- **State what was cut and why.** "Removed filler" isn't enough - say what it was.
- **Check style-feedback.md.** The operator's corrections apply here too.
- **Search-status for verification.** Verify SEO claims against primary sources.
