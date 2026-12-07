---
name: template-learn
description: Ingest an existing deliverable template — report, deck, brief, audit, or any recurring document — and produce a reusable blueprint that skills follow to reproduce the exact format. Run once per deliverable type per client.
---

# Template Learn

## Purpose
Agency teams have invested real time building deliverable formats that clients expect.
This skill analyzes an existing deliverable and produces a blueprint — a structured
specification that any Monarch skill can follow to reproduce that format exactly.

The goal is automation without format shift. Output produced from a blueprint should
look like it came from the same person who built the original.

## When to use
- "Learn this template" / "learn this format"
- "Here's our [report/brief/deck/audit] — use this format going forward"
- When uploading any existing deliverable to a Claude Desktop project for the first time
- When a skill's built-in output format doesn't match the team's established format

Run once per deliverable type. The blueprint it produces is saved to the project and
used by every future session.

## What it can learn from

### Document types
- **Monthly/quarterly reports** — hand off to `report-setup` for data-source-aware
  blueprint (template-learn handles format; report-setup adds the data pipeline)
- **Content briefs** — section structure, keyword placement, metadata fields
- **Technical audits** — checklist structure, severity scales, finding format
- **SEO news briefs / decks** — slide structure, item format, sourcing display
- **Strategy documents** — section hierarchy, recommendation format, prioritization
- **Client presentations** — slide order, data display, talking points format
- **Any recurring deliverable** — anything produced more than once in the same format

### Input formats
- Uploaded files (PPTX, DOCX, PDF, MD, Google Docs link)
- Pasted text (formatted or plain)
- Screenshots of a deliverable (use page-reader for visual analysis)
- Description from memory ("our brief has these sections...")

Best results come from a completed example, not an empty template — a filled-in
deliverable shows how data is actually presented, not just where it goes.

## Process

### 1. Identify the deliverable type
Ask (or infer from the input):
- What is this? (monthly report, content brief, audit, deck, etc.)
- How often is it produced? (monthly, per-project, one-time)
- Who reads it? (client, internal team, stakeholders)
- Which Monarch skill(s) will produce this output?

### 2. Analyze the structure
Read the entire deliverable and extract:

**Document skeleton:**
- Section order (exact sequence, not alphabetical or logical reordering)
- Section names (exact wording — "Performance Overview" not "Performance Summary")
- Heading hierarchy (H1/H2/H3 nesting)
- Section lengths (approximate — is this a paragraph section or a data table?)
- Fixed sections vs. conditional sections (always present vs. only when relevant)

**Data presentation:**
- How numbers are displayed (tables, inline, charts, comparison format)
- Date formats used (Month YYYY, MM/DD/YYYY, etc.)
- Number formatting (commas, decimal places, percentage display)
- Comparison format (vs. prior period, vs. target, YoY, MoM)
- How changes are expressed ("up 15%", "+15%", "increased by 15 percentage points")
- Chart types used and what data they display

**Writing style:**
- Voice (first person plural "we", third person "the team", direct address "you")
- Tense (past for reporting, present for recommendations, future for next steps)
- Sentence structure (bullets vs. narrative paragraphs vs. mixed)
- Jargon level (technical SEO terms explained or assumed known?)
- How recommendations are framed (imperative "do X", suggestive "consider X",
  objective-framed "Objective: X. Expected payoff: Y")

**Visual/formatting conventions:**
- Color usage (for status, for emphasis, for data categories)
- Bold/italic patterns (what gets emphasized and how)
- Table styles (borders, header formatting, alignment)
- Callout/highlight boxes (how key findings are surfaced)
- For decks: slide layout patterns, logo placement, footer content

**Metadata and boilerplate:**
- Header/footer content (logos, page numbers, confidentiality notices)
- Cover page format
- Table of contents (yes/no, format)
- Appendix structure
- Disclaimer or methodology notes

### 3. Identify the data contract
Map where each piece of data comes from and how it gets into the deliverable:

```
| Section | Data needed | Source | Format in doc |
|---|---|---|---|
| Traffic overview | Sessions, users, pageviews | GA4 | Table + line chart |
| Keyword rankings | Top 20 keywords + position | GSC or SEMrush | Table, sorted by position |
| ... | ... | ... | ... |
```

This becomes the data acquisition checklist that the producing skill follows.

### 4. Produce the blueprint

Output a blueprint file in this format:

```markdown
# Blueprint: [deliverable name]

**Type:** [monthly report / content brief / audit / deck / etc.]
**Produces:** [what format — text, PPTX, DOCX, MD]
**Frequency:** [monthly / per-project / one-time / as-needed]
**Audience:** [client / internal / stakeholders]
**Skill(s):** [which Monarch skills use this blueprint]
**Learned from:** [description of source — "November 2026 monthly report for [client]"]

## Document structure

### Section 1: [exact section name]
- **Position:** [1st section after cover]
- **Required:** [always / conditional — when?]
- **Length:** [1 paragraph / half page / full page / varies]
- **Content type:** [narrative / table / chart / mixed]
- **Description:** [what this section contains and its purpose]
- **Data sources:** [what data feeds this section]
- **Example opening:** [verbatim or paraphrased opening line pattern]

### Section 2: [exact section name]
...

## Data contract
| Data point | Source | Acquisition | Format |
|---|---|---|---|
| [metric] | [tool] | [MCP/API/manual export/calculated] | [how it appears] |

## Style rules
- **Voice:** [description]
- **Tense:** [pattern]
- **Numbers:** [formatting rules]
- **Dates:** [format]
- **Changes:** [how increases/decreases are expressed]
- **Recommendations:** [how they're framed]
- **Emphasis:** [bold/italic patterns]

## Visual rules (if applicable)
- **Colors:** [usage patterns]
- **Tables:** [style description]
- **Charts:** [types and when each is used]
- **Callouts:** [how key findings are highlighted]

## Fixed elements
- **Header:** [content]
- **Footer:** [content]
- **Cover:** [format description]
- **Boilerplate:** [any standard text that appears every time]

## Quality checklist
Before delivery, verify:
- [ ] All sections present in correct order
- [ ] All data points populated (no placeholders left)
- [ ] Number formatting consistent throughout
- [ ] Voice and tense consistent
- [ ] [deliverable-specific checks]
```

### 5. Present for review
Show the blueprint to the operator before saving. Ask:
- "Does this capture your format accurately?"
- "Is anything missing or described incorrectly?"
- "Are there sections I should mark as conditional vs. required?"

### 6. Save instructions
Once approved, tell the operator:

```
Save this blueprint as: blueprint-[deliverable-name].md

Add it to your Claude Desktop project knowledge so every future session
has it. When you run [skill name], it will follow this format automatically.
```

## How skills use blueprints

Every skill that produces output checks for blueprints in this order:

1. **Client-specific blueprint** — `blueprint-[deliverable]-[client].md` in project
   knowledge
2. **Company-wide blueprint** — `blueprint-[deliverable].md` in project knowledge
3. **Built-in format** — the skill's own default structure

When a blueprint exists:
- Section order follows the blueprint exactly — never reorder
- Section names use the blueprint's exact wording — never rename
- Data formatting follows the blueprint's style rules — never invent a different format
- Voice matches the blueprint — never shift register
- Visual conventions match — never introduce new formatting patterns
- Fixed elements are reproduced verbatim

When a blueprint and a skill's built-in format conflict, the blueprint wins. The
blueprint is the client's format; the skill provides the content and data.

## Updating blueprints
When a template changes:
- Run template-learn again on the updated deliverable
- Compare the new blueprint against the existing one
- Present the differences to the operator
- On approval, replace the old blueprint

## Integration with report-setup
For monthly/quarterly reports, template-learn and report-setup work together:
- **template-learn** captures the format, style, and structure
- **report-setup** adds the data pipeline: sources, filters, date logic, acquisition steps
- Together they produce a complete blueprint + data contract

For non-report deliverables (briefs, audits, decks), template-learn works alone.

## Rules
- **Never alter the learned format.** The whole point is format fidelity. If a section
  seems unnecessary, note it but keep it.
- **A filled example beats an empty template.** Always prefer analyzing a completed
  deliverable over a blank skeleton. The filled version shows real data presentation
  patterns.
- **Capture exact wording.** Section names, standard phrases, and boilerplate are
  reproduced verbatim. "Key Takeaways" is not "Key Findings" is not "Summary."
- **Ask when unsure.** If a formatting choice could be intentional or accidental (e.g.,
  inconsistent bullet styles), ask the operator rather than guessing.
- **One blueprint per deliverable type.** Don't combine the monthly report blueprint
  with the content brief blueprint. Each gets its own file.
- **Blueprints are project knowledge.** They live in the Claude Desktop project, not
  in the Monarch repo. The repo provides the skills; the project provides the templates.
