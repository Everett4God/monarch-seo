---
name: template-learn
description: Ingest an existing deliverable template - report, deck, brief, audit, or any recurring document - and produce a reusable blueprint that skills follow to reproduce the exact format. Run once per deliverable type per client.
---

# Template Learn

## Purpose
Agency teams have invested real time building deliverable formats that clients expect.
This skill analyzes an existing deliverable and produces a blueprint - a structured
specification that any Monarch skill can follow to reproduce that format exactly.

The goal is automation without format shift. Output produced from a blueprint should
look like it came from the same person who built the original.

## When to use

**First priority during setup.** This is the first skill to run when onboarding
a new team or client. Before producing any deliverable, learn the team's existing
templates. The agent should work like an associate who studies how the team does
things before producing anything on their own.

- "Learn this template" / "learn this format"
- "Here's our [report/brief/deck/audit] - use this format going forward"
- When a user shares an existing deliverable for the first time (uploaded to a Claude
  Desktop project, or dropped into the client folder in Claude Code)
- When a skill's built-in output format doesn't match the team's established format
- **Proactive:** When asked to produce a deliverable and no blueprint exists, ask:
  "Do you have an existing template or a past example I can learn from? I'll match
  your format exactly." Only fall back to the built-in format if the operator says
  there is no existing template.

Run once per deliverable type. The blueprint it produces is saved to the project and
used by every future session.

**To improve an existing blueprint:** Run `template-learn improve` (or say "improve
this template"). The agent reads the client's `blueprints/usage-log.md`, the record
of every deliverable built from that blueprint, and proposes specific,
evidence-backed improvements. See "Improving blueprints" below.

**To log what was actually sent:** When the operator shares the final version of a
deliverable ("here's what we sent", "this is the version that went out"), find the
matching draft in `data/drafts/`, compare the two, and add the differences to that
draft's entry in `blueprints/usage-log.md` under "Final as sent". If there's no
saved draft, add a new entry that describes the final version's differences from
the blueprint.

## What it can learn from

### Document types
- **Monthly/quarterly reports** - includes the full data pipeline: sources, filters,
  date logic, acquisition steps, in addition to format/style
- **Content briefs** - section structure, keyword placement, metadata fields
- **Technical audits** - checklist structure, severity scales, finding format
- **SEO news briefs / decks** - slide structure, item format, sourcing display
- **Strategy documents** - section hierarchy, recommendation format, prioritization
- **Client presentations** - slide order, data display, talking points format
- **Any recurring deliverable** - anything produced more than once in the same format

### Input formats
- Uploaded files (PPTX, DOCX, PDF, MD, Google Docs link)
- Pasted text (formatted or plain)
- Screenshots of a deliverable (use page-reader for visual analysis)
- Description from memory ("our brief has these sections...")

Best results come from a completed example, not an empty template - a filled-in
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
- Section names (exact wording - "Performance Overview" not "Performance Summary")
- Heading hierarchy (H1/H2/H3 nesting)
- Section lengths (approximate - is this a paragraph section or a data table?)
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

### 2b. Report-specific: data pipeline

When the deliverable is a recurring report (monthly, quarterly, etc.), also
identify for each data point:
- **How to access it** - MCP connector, API, manual export, web UI, or provided by user
- **Filters and segments** - branded vs. non-branded, landing pages, device, country, etc.
- **Settings and configurations** - report view, attribution model, date granularity,
  property/profile selection
- **Date range logic** - how the reporting period is determined (last full calendar month,
  rolling 30 days, etc.) and what comparison period is used (MoM, YoY, vs. target)
- **Acquisition split** - what Monarch can fetch via connectors vs. what the user must
  provide manually, with exact export steps for each manual item

This information feeds into the data contract (step 3) and produces the acquisition
checklist that `monthly-report` follows.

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
**Produces:** [what format - text, PPTX, DOCX, MD]
**Frequency:** [monthly / per-project / one-time / as-needed]
**Audience:** [client / internal / stakeholders]
**Skill(s):** [which Monarch skills use this blueprint]
**Learned from:** [description of source - "November 2026 monthly report for [client]"]

## Document structure

### Section 1: [exact section name]
- **Position:** [1st section after cover]
- **Required:** [always / conditional - when?]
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

Claude Code: save it in the client folder's blueprints/ directory (offer to
write it there yourself). Claude Desktop: add it to the project knowledge.
Either way every future session has it. When you run [skill name], it will follow this format automatically.
```

## How skills use blueprints

Every skill that produces output checks for blueprints in this order:

1. **Client-specific blueprint** - `blueprint-[deliverable]-[client].md` in project
   knowledge
2. **Company-wide blueprint** - `blueprint-[deliverable].md` in project knowledge
3. **Built-in format** - the skill's own default structure

When a blueprint exists:
- Section order follows the blueprint exactly - never reorder
- Section names use the blueprint's exact wording - never rename
- Data formatting follows the blueprint's style rules - never invent a different format
- Voice matches the blueprint - never shift register
- Visual conventions match - never introduce new formatting patterns
- Fixed elements are reproduced verbatim

When a blueprint and a skill's built-in format conflict, the blueprint wins. The
blueprint is the client's format; the skill provides the content and data.

## Updating blueprints
When a template changes:
- Run template-learn again on the updated deliverable
- Compare the new blueprint against the existing one
- Present the differences to the operator
- On approval, replace the old blueprint

## Improving blueprints

Trigger: `template-learn improve`, "improve this template" or "how can we improve
this template?"

The evidence comes from `blueprints/usage-log.md` in the client folder. The
delivery check in CLAUDE.md saves every draft built from a blueprint and logs
what the operator changed in the session, and what changed between the draft
and the version that was sent, when the operator shares it. This mode reads the
log entries for one blueprint and proposes improvements from the patterns in
them.

- Read every entry for the blueprint before proposing anything.
- A pattern needs two or more entries behind it. Cite the entries (dates) in
  the proposal's evidence.
- If the log has fewer than two entries for this blueprint, say so and ask the
  operator to run a few more deliverables, or to describe what they usually
  change, instead of guessing.
- In Claude Desktop Projects, read the `usage-log.md` project file the operator
  keeps up to date.

### What it looks for

**Structural patterns:**
- Sections that the operator always removes or skips - may not be needed,
  or may need to be conditional instead of required
- Sections that always get rewritten after delivery - the blueprint's
  description of that section may not match what the team actually wants
- Sections that are always expanded beyond their blueprint length - the
  blueprint may underspecify
- Section order that the operator consistently rearranges - the blueprint
  order may not match the audience's reading flow

**Data presentation:**
- Numbers or comparisons that the operator always reformats - the
  blueprint's formatting rules may not match the team's preference
- Tables that always get additional columns - the data contract may be
  missing fields the audience expects
- Charts that get replaced with a different type - the blueprint's chart
  spec may not fit the data
- Metric thresholds that always trigger manual annotation - could be
  built into the blueprint as conditional formatting rules

**Writing and style:**
- Tone corrections that repeat across deliverables - the voice spec may
  need adjustment
- Jargon that the operator always simplifies or expands - the audience
  jargon level may be wrong
- Recommendation framing that always gets reworded - the blueprint's
  recommendation style may not match how the team presents action items

**Efficiency:**
- Boilerplate sections that could be fully automated (methodology notes,
  disclaimers, data source descriptions)
- Data points that are always manually calculated - could be added to the
  data contract for automatic acquisition
- Cross-references between sections that could be linked automatically

### How it proposes changes

Each improvement is presented as:

```
## Proposed improvement: [short name]

**What:** [specific change to the blueprint]
**Evidence:** [what was observed - be specific: "In the last 3 monthly
reports, the operator removed the 'Methodology' section every time"]
**Why it helps:** [expected benefit - time saved, better audience fit,
fewer post-delivery edits]
**Risk:** [what could go wrong if this change is wrong]

Apply? [yes / no / modify]
```

### Rules for improvements

- **Every proposal needs evidence.** No speculative improvements. "This
  section seems unnecessary" is not evidence. "This section was removed
  in 3 of the last 4 deliverables" is.
- **Propose, never apply.** The operator approves every change. The
  blueprint is the team's document - the agent suggests, the team decides.
- **Small changes over big rewrites.** One improvement at a time is easier
  to evaluate than a full blueprint overhaul. Batch related changes (e.g.,
  "these three sections are always skipped") but don't mix unrelated ones.
- **Preserve what works.** If a section or format has never been modified
  after delivery, it's working. Don't propose changes to it just because
  a "better" format exists in theory.
- **Track accepted and rejected proposals.** When an improvement is
  rejected, note it so the agent doesn't propose the same change again.
  When accepted, update the blueprint and note the change date and reason
  in a `## Change log` section at the bottom of the blueprint.

## Report data pipeline

For monthly/quarterly reports, template-learn produces a complete blueprint that
includes both the format/style specification and the full data pipeline. The
blueprint's data contract section is extended with:

- **Acquisition checklist** grouped by source - what Monarch can fetch (via MCP, API,
  browser) vs. what the user provides (exports, screenshots, manual lookups)
- **Export instructions** - for each manual item, exact steps: where to go, what to
  click, what filters to set, what format to export
- **Date logic** - how to calculate the reporting period and comparison periods for
  each data point, so `monthly-report` can determine the correct windows automatically
- **Connector mapping** - which MCP connectors or APIs serve each data point, with
  fallback to manual export when unavailable

The `monthly-report` skill reads this blueprint to know what to fetch, what to ask
for, and how to present each data point.

For non-report deliverables (briefs, audits, decks), the data pipeline steps are
skipped and template-learn produces a format-only blueprint.

## Execution rules
- **Start analyzing the document immediately.** Don't explain what
  template-learn does. The operator invoked it - they know.
- **Present the blueprint, not the analysis process.** The operator
  sees the finished blueprint and reviews it. They don't need a
  play-by-play of what you noticed.
- **Batch your questions.** If multiple aspects are ambiguous, ask
  about all of them at once.

## Rules
- **Never alter the learned format.** Format fidelity is the point.
- **A filled example beats an empty template.**
- **Capture exact wording.** "Key Takeaways" ≠ "Key Findings" ≠ "Summary."
- **Ask when unsure.** Don't guess at intentional vs. accidental formatting.
- **One blueprint per deliverable type.**
- **Blueprints are project knowledge.** They live in the project, not the repo.
