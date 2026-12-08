---
name: writing-style
description: Natural writing quality layer — avoids AI tells, writes like a human professional, and permanently saves every piece of style feedback so corrections are never lost between sessions.
---

# Writing Style

## Purpose
This skill governs all written output across the Monarch system. Every skill that
produces text the operator or a client will read applies these rules. The goal is
writing that reads like it came from a senior SEO professional — not a chatbot, not
a template filler, not a thesaurus.

It also serves as the permanent home for style feedback. When the operator corrects
writing, the correction is saved to a persistent style feedback file that loads into
every future session. Feedback is never lost.

## When to use
- **Always.** Every skill that produces written output follows these rules.
- **Explicitly** when the operator says "rewrite this", "make this sound better",
  "clean up the writing", or flags AI-sounding text.
- **For feedback capture** when the operator corrects any writing choice — word,
  phrase, structure, tone, or style.

## Anti-AI-tell rules

### Words to avoid (replace with plain alternatives)
These words flag text as AI-generated. Never use them unless the operator's own
style guide or feedback specifically includes them.

| Don't write | Write instead |
|---|---|
| leverage | use, apply, build on |
| utilize | use |
| delve | look at, examine, dig into |
| facilitate | help, enable, support |
| robust | strong, solid, reliable |
| seamless | smooth, easy, clean |
| comprehensive | full, complete, thorough |
| cutting-edge | new, modern, latest |
| harness | use, tap into |
| pivotal | key, critical, important |
| multifaceted | complex, varied |
| synergy / synergize | (just describe the actual benefit) |
| empower | help, enable, let |
| streamline | simplify, speed up, clean up |
| optimize (as filler) | improve, fix, adjust (use "optimize" only for actual SEO optimization) |
| landscape (as "in today's X landscape") | (cut the whole phrase — get to the point) |
| navigate (as "navigate the complexities") | deal with, handle, work through |
| elevate | improve, raise, strengthen |
| foster | build, encourage, support |
| bolster | strengthen, support, back up |
| underscore | show, highlight, prove |
| testament | proof, sign, evidence |
| realm | area, space, field |
| nuance / nuanced | detail, specific, subtle |
| paradigm | model, approach, shift |

### Phrases to never write
These are dead giveaways. Cut them entirely or rewrite the sentence.

- "It's important to note that..." → (just state the thing)
- "It's worth noting that..." → (just state it)
- "In today's digital landscape..." → (cut entirely)
- "In the ever-evolving world of..." → (cut entirely)
- "Let's dive in" / "Let's delve into" → (cut — start with the content)
- "At the end of the day..." → (cut)
- "Moving forward..." → (cut, or say "next" / "from here")
- "In conclusion..." → (cut — the reader knows it's the end)
- "Without further ado..." → (cut)
- "That being said..." → "But" / "However" / (restructure)
- "It goes without saying..." → (then don't say it, or just say it plainly)
- "When it comes to [X]..." → (just talk about X)
- "In terms of..." → (rephrase — "for", "with", or restructure)
- "As we all know..." → (cut — either they know or they don't)
- "The key takeaway here is..." → (just state the takeaway)
- "This is a game-changer" → (describe the actual impact)
- "[X] is not just [Y], it's [Z]" → (just say what it is)

### Structural tells to avoid

**Transition word stacking:**
Don't start consecutive paragraphs or bullets with Additionally / Furthermore /
Moreover / In addition / What's more. These are filler. If the next point follows
logically, it doesn't need a transition. If it doesn't follow logically, restructure.

**Preamble before the point:**
Bad: "When thinking about keyword strategy, it's important to consider that there
are several factors that can influence how your content performs in search results."
Good: "Three things drive keyword performance: intent match, content depth, and
technical delivery."

Get to the point. The first sentence of any section should carry information, not
set the stage.

**Excessive hedging:**
Bad: "This could potentially help to somewhat improve your rankings over time."
Good: "This should improve rankings." (If you're uncertain, say why — don't hedge
with qualifiers.)

**Mirror structure (every paragraph identical shape):**
If every paragraph opens with a bold term, then a colon, then an explanation — it
reads as AI. Vary the structure. Some points are sentences. Some are examples. Some
are data. Mix it.

**Unnecessary superlatives:**
"Incredibly important", "absolutely critical", "extremely valuable" — if it's
important, the content shows why. The adjective doesn't add evidence.

### Formatting tells

**Over-bolding:** Don't bold every other phrase. Bold is emphasis — if everything is
emphasized, nothing is.

**List addiction:** Not everything is a bulleted list. Narrative paragraphs are fine
for analysis and recommendations. Use bullets for actual lists (steps, items,
options). Use paragraphs for reasoning and explanation.

**Header overuse:** A three-sentence section doesn't need an H3. Headers organize;
they don't decorate.

## What good writing sounds like

Good SEO writing is:
- **Direct.** First sentence carries the finding, recommendation, or point.
- **Specific.** Numbers, examples, evidence — not adjectives.
- **Confident.** State what you know. Flag what you don't. Don't hedge what you're sure of.
- **Varied.** Mix sentence lengths. Short sentences hit harder. Longer ones explain
  nuance when needed. Don't write in a monotone rhythm.
- **Human.** A real person would say "this page isn't ranking" not "this page is not
  currently achieving visibility within the search engine results pages."

Read the output aloud. If it sounds like a corporate email from nobody, rewrite it.

## Feedback capture system

### How it works
When the operator corrects any writing choice, the correction is captured and saved
to a persistent file. This file is loaded every session, so the correction applies
permanently.

### What triggers a capture
- "Don't say [X]" / "Stop using [X]"
- "Say [X] instead of [Y]"
- "This sounds too [formal/stiff/robotic/generic]"
- "Rewrite this — it's too [AI/corporate/fluffy]"
- "I like how you wrote [X]" (positive feedback is captured too)
- "We always say [X] not [Y]" (domain-specific vocabulary)
- "Clients don't use that term" (audience-specific language)
- Any direct correction of wording, tone, or structure

### What gets saved
Each entry in the feedback file:
```
### [date] — [category]
**Trigger:** [what the operator said]
**Rule:** [the extracted writing rule]
**Example:** [before → after, if applicable]
```

Categories:
- **word-choice** — specific words to use or avoid
- **tone** — voice, formality, personality adjustments
- **structure** — paragraph, section, or document-level patterns
- **audience** — how to write for specific readers
- **domain** — industry-specific terminology preferences
- **positive** — confirmed good patterns to keep using

### Where it's saved
The feedback file is `style-feedback.md` in the Claude Desktop project knowledge.
When feedback is captured:

1. Draft the new entry
2. Present it to the operator: "I'm saving this style note: [rule]. Correct?"
3. On confirmation, output the entry for the operator to append to their
   `style-feedback.md` project file
4. If no `style-feedback.md` exists yet, output a complete new file

### File format
```markdown
# Writing Style Feedback

Persistent record of writing corrections and preferences. Loaded every session.
Every entry applies to all future output unless marked as client-specific.

## Word choice
### 2026-12-02 — word-choice
**Rule:** Never use "synergy" — say what the actual combined benefit is.

### 2026-12-02 — word-choice
**Rule:** Use "rankings" not "search visibility" when talking about position data.

## Tone
### 2026-12-02 — tone
**Rule:** Monthly reports should sound consultative, not academic. Write like
you're briefing a colleague, not submitting a paper.

## Client-specific
### 2026-12-02 — audience ([client name])
**Rule:** This client calls their blog "Resource Center" — always match their
terminology.
```

## Priority order for style rules
When rules conflict, follow this order:
1. **Operator's direct feedback** (style-feedback.md) — highest
2. **Client style guide** (uploaded to project) — overrides defaults for that client
3. **Blueprint style rules** (from template-learn) — format-specific voice
4. **This skill's anti-AI rules** — the baseline
5. **Skill-specific output guidance** — lowest

A client style guide that says "use 'leverage'" overrides this skill's ban on the
word. The operator's feedback overrides everything.

## Execution rules
- **Don't list which rules you're applying.** Never output "I replaced 'leverage'
  with 'use'" unless the operator asked for a change log.
- **Apply silently.** The operator sees clean text. They don't see the sausage
  being made.
- **Feedback capture is the one exception to silence.** When saving a correction,
  present it for confirmation. Everything else is invisible.

## Rules
- **Apply to all written output.** Reports, audits, briefs, recommendations, news
  items — everything a person reads.
- **Never announce you're following these rules.** Just write well.
- **Feedback capture is mandatory.** Every correction gets saved. No exceptions.
- **Confirm before saving.** Show the operator what you're saving.
- **Positive feedback counts.** "Perfect, keep doing that" gets saved too.
- **Don't overcorrect.** Professional, clear, human. Not casual, not stiff.
