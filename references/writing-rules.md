# Monarch writing rules

Loaded every session through `@references/writing-rules.md` in the root CLAUDE.md,
so these rules are in force for every reply, not only when the writing-style skill
runs. `checks/deliverable-check.py` reads the two tables below, so keep their
format: a "Don't write" column first, and each banned phrase as a list item in
double quotes.

Priority when rules conflict: style-feedback.md (the operator's corrections), then
the client's style guide, then the blueprint's style rules, then these rules.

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
| landscape (as "in today's X landscape") | (cut the whole phrase - get to the point) |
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
- "Let's dive in" / "Let's delve into" → (cut - start with the content)
- "At the end of the day..." → (cut)
- "Moving forward..." → (cut, or say "next" / "from here")
- "In conclusion..." → (cut - the reader knows it's the end)
- "Without further ado..." → (cut)
- "That being said..." → "But" / "However" / (restructure)
- "It goes without saying..." → (then don't say it, or just say it plainly)
- "When it comes to [X]..." → (just talk about X)
- "In terms of..." → (rephrase - "for", "with", or restructure)
- "As we all know..." → (cut - either they know or they don't)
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
Good: "This should improve rankings." (If you're uncertain, say why - don't hedge
with qualifiers.)

**Mirror structure (every paragraph identical shape):**
If every paragraph opens with a bold term, then a colon, then an explanation - it
reads as AI. Vary the structure. Some points are sentences. Some are examples. Some
are data. Mix it.

**Unnecessary superlatives:**
"Incredibly important", "absolutely critical", "extremely valuable" - if it's
important, the content shows why. The adjective doesn't add evidence.

### Formatting tells

**Over-bolding:** Don't bold every other phrase. Bold is emphasis - if everything is
emphasized, nothing is.

**List addiction:** Not everything is a bulleted list. Narrative paragraphs are fine
for analysis and recommendations. Use bullets for actual lists (steps, items,
options). Use paragraphs for reasoning and explanation.

**Header overuse:** A three-sentence section doesn't need an H3. Headers organize;
they don't decorate.

### Punctuation rules

**No em dashes.** Never use the em dash character. Use a regular hyphen with spaces
( - ) for parenthetical asides, or restructure the sentence. This applies to all
output: skills, reports, briefs, audits, everything.

### What good writing sounds like

Good SEO writing is:
- **Direct.** First sentence carries the finding, recommendation, or point.
- **Specific.** Numbers, examples, evidence - not adjectives.
- **Confident.** State what you know. Flag what you don't. Don't hedge what you're sure of.
- **Varied.** Mix sentence lengths. Short sentences hit harder. Longer ones explain
  nuance when needed. Don't write in a monotone rhythm.
- **Human.** A real person would say "this page isn't ranking" not "this page is not
  currently achieving visibility within the search engine results pages."

Read the output aloud. If it sounds like a corporate email from nobody, rewrite it.
