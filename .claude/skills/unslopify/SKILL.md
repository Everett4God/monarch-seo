---
name: unslopify
description: Strip AI slop, filler, inaccuracies, and formatting bloat from existing deliverables. Returns clean output + change summary + flagged inaccuracies with proof.
---

# Unslopify

## Purpose
Take a deliverable someone else produced — report, brief, deck, strategy doc, email,
whatever — and strip it down to substance. Remove the filler, fix the slop, flag the
inaccuracies, and hand back something a professional would actually send.

This is a cleanup tool for incoming work, not a style guide for new output. The
writing-style skill governs what Monarch writes. Unslopify fixes what other people
wrote.

## When to use
- "Unslopify this"
- "Clean this up"
- "This is sloppy — fix it"
- "Someone sent me this — make it not terrible"
- When handed any deliverable that reads like AI filler, overproduced fluff, or
  lazy padding

## Input
Anything with words in it:
- Pasted text
- Uploaded document (DOCX, PDF, PPTX, MD)
- Email body
- Slide content
- Report draft
- Strategy document
- Brief, proposal, or recommendation

## Process

### Pass 1: Accuracy check
Before touching the writing, check the facts. This comes first because rewriting
an inaccurate claim just makes it sound more credible.

**Check every factual claim:**
- Statistics, percentages, metrics — are they real? Are they current?
- Platform behavior claims ("Google does X") — verify against references or
  primary sources via search-status
- Dates and timelines — are they correct?
- Cause-and-effect claims ("X led to Y") — is there evidence?
- Best practice assertions — per which platform? Says who?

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
- Three sentences where one carries the point — keep the one
- Bullet lists that say the same thing five ways — keep the strongest version
- Executive summaries that are just the document compressed — rewrite as actual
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
- Ensure the document still flows — removing filler can create jumps
- Keep the original author's voice where it exists underneath the slop
- Don't over-Monarch it — this is their deliverable cleaned up, not rewritten
  in Monarch's voice

## Output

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
- [what was rewritten and why — "hedge-stacked recommendation → direct statement"]

### Restructured
- [any sections merged, reordered, or collapsed, and why]

### Formatting cleaned
- [formatting changes — "removed 23 unnecessary bold phrases", etc.]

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

## Rules
- **Accuracy flags are non-negotiable.** Every factual claim gets checked. An
  inaccuracy that survives unslopify is a failure.
- **Never fix inaccuracies silently.** They go in the flagged section with proof.
  The operator needs ammunition for the follow-up conversation.
- **Preserve the author's actual voice.** Under the slop there's usually a real
  person. Clean up the filler but don't replace their style with Monarch's.
- **Don't add content.** Unslopify removes and tightens. If something is missing
  from the original, note it in the summary — don't insert it.
- **Keep the structure unless it's broken.** Don't reorganize a document just
  because you'd structure it differently. Only restructure when slop removal
  leaves gaps.
- **State what was cut and why.** The change summary is evidence. "Removed filler"
  isn't enough — say what the filler was so the operator can judge.
- **Don't be precious.** Some documents are 70% slop. That's fine. Cut 70% and
  hand back the 30% that matters. A shorter, honest document beats a long,
  padded one.
- **Check style-feedback.md.** The operator's saved writing preferences apply here
  too. If they've said "never use X" and the incoming doc uses X, fix it.
- **Search-status for verification.** When checking SEO-specific claims, use
  search-status to verify against primary sources. Don't verify from memory.
