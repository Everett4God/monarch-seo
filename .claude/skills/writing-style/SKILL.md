---
name: writing-style
description: Natural writing quality layer - avoids AI tells, writes like a human professional, and permanently saves every piece of style feedback so corrections are never lost between sessions.
---

# Writing Style

## Trigger
- **Always.** Every skill that produces written output follows these rules.
- **Explicitly** when the operator says "rewrite this", "make this sound better",
  "clean up the writing", or flags AI-sounding text.
- **For feedback capture** when the operator corrects any writing choice - word,
  phrase, structure, tone, or style.

## Process

### Anti-AI-tell rules

The rules live in `references/writing-rules.md`, which the root CLAUDE.md loads
every session, so they apply to every reply whether or not this skill runs. This
skill adds the feedback capture below.

<!-- include: references/writing-rules.md -->

### Feedback capture system

### How it works
When the operator corrects any writing choice, the correction is captured and saved
to a persistent file. In Claude Code the client's CLAUDE.md imports that file with
`@style-feedback.md`, so it loads at the start of every session in that client and
the correction applies from then on. In Claude Desktop Projects it lives in project
knowledge, which the project reads every chat.

### What triggers a capture
- "Don't say [X]" / "Stop using [X]"
- "Say [X] instead of [Y]"
- "This sounds too [formal/stiff/robotic/generic]"
- "Rewrite this - it's too [AI/corporate/fluffy]"
- "I like how you wrote [X]" (positive feedback is captured too)
- "We always say [X] not [Y]" (domain-specific vocabulary)
- "Clients don't use that term" (audience-specific language)
- Any direct correction of wording, tone, or structure

### What gets saved
Each entry in the feedback file:
```
### [date] - [category]
**Trigger:** [what the operator said]
**Rule:** [the extracted writing rule]
**Example:** [before → after, if applicable]
```

Categories:
- **word-choice** - specific words to use or avoid
- **tone** - voice, formality, personality adjustments
- **structure** - paragraph, section, or document-level patterns
- **audience** - how to write for specific readers
- **domain** - industry-specific terminology preferences
- **positive** - confirmed good patterns to keep using

### Where it's saved
The feedback file is `style-feedback.md`: in the client folder for Claude Code
(created by bin/init-client), or in the project knowledge for Claude Desktop.
When feedback is captured:

1. Draft the new entry
2. Present it to the operator: "I'm saving this style note: [rule]. Correct?"
3. On confirmation:
   - **Claude Code:** append the entry to `style-feedback.md` in the client folder
     yourself, under the matching category heading, and say it's saved. Create the
     file from the format below if it's missing. In a session opened with
     `monarch --root`, ask which client the note belongs to, or save it to the
     root `style-feedback.md` if it applies to every client.
   - **Claude Desktop Projects:** you can't write files, so output the entry for
     the operator to add to the `style-feedback.md` project file, or a complete
     new file if none exists yet.

### File format
```markdown
# Writing Style Feedback

Persistent record of writing corrections and preferences. Loaded every session.
Every entry applies to all future output unless marked as client-specific.

### Word choice
### 2026-12-02 - word-choice
**Rule:** Never use "synergy" - say what the actual combined benefit is.

### 2026-12-02 - word-choice
**Rule:** Use "rankings" not "search visibility" when talking about position data.

### Tone
### 2026-12-02 - tone
**Rule:** Monthly reports should sound consultative, not academic. Write like
you're briefing a colleague, not submitting a paper.

### Client-specific
### 2026-12-02 - audience ([client name])
**Rule:** This client calls their blog "Resource Center" - always match their
terminology.
```

### Priority order for style rules
When rules conflict, follow this order:
1. **Operator's direct feedback** (style-feedback.md) - highest
2. **Client style guide** (uploaded to project) - overrides defaults for that client
3. **Blueprint style rules** (from template-learn) - format-specific voice
4. **This skill's anti-AI rules** - the baseline
5. **Skill-specific output guidance** - lowest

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
  items - everything a person reads.
- **Never announce you're following these rules.** Just write well.
- **Feedback capture is mandatory.** Every correction gets saved. No exceptions.
- **Confirm before saving.** Show the operator what you're saving.
- **Positive feedback counts.** "Perfect, keep doing that" gets saved too.
- **Don't overcorrect.** Professional, clear, human. Not casual, not stiff.
