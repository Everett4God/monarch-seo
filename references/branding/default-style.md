# Monarch Default Branding

The default visual style for all Monarch output when no client or company brand guide
has been provided. Neutral, professional, and clean — no agency or client branding
anywhere.

This file is the fallback. When the operator uploads a brand guide or style guide to
the project, those rules override everything here.

## Colors

### Primary palette
- **Primary:** #1A365D (deep navy) — headings, emphasis, chart primary
- **Secondary:** #2B6CB0 (medium blue) — subheadings, links, chart secondary
- **Accent:** #38A169 (green) — positive indicators, growth, improvements
- **Warning:** #D69E2E (amber) — caution indicators, attention needed
- **Danger:** #E53E3E (red) — negative indicators, declines, critical issues
- **Neutral:** #718096 (gray) — body text, secondary information

### Background and surface
- **Background:** #FFFFFF (white)
- **Surface:** #F7FAFC (light gray) — cards, callout boxes, table headers
- **Border:** #E2E8F0 (light border)

### Chart colors (ordered for series)
1. #2B6CB0 (blue)
2. #38A169 (green)
3. #D69E2E (amber)
4. #9F7AEA (purple)
5. #ED8936 (orange)
6. #E53E3E (red)
7. #718096 (gray)

Use in this order for multi-series charts. Sufficient contrast between adjacent
colors for accessibility.

## Typography

### Font stack
- **Headings:** System sans-serif (Segoe UI, Roboto, Helvetica Neue, Arial)
- **Body:** Same stack — no custom fonts needed
- **Monospace (data/code):** System monospace (Consolas, Monaco, Courier New)

### Sizes (relative to base)
- **H1:** 24pt — document/deck title only
- **H2:** 18pt — section headings
- **H3:** 14pt — subsection headings
- **Body:** 11pt — standard text
- **Small:** 9pt — footnotes, source citations, dates

### Weight
- **Bold** for headings and emphasis only — not for every other phrase
- **Regular** for body text
- **Light** is not used (accessibility concern at small sizes)

## Report styling

### Page layout
- **Margins:** 1 inch all sides (standard)
- **Line spacing:** 1.15 (comfortable reading, not wasteful)
- **Paragraph spacing:** 6pt after

### Tables
- **Header row:** Surface color (#F7FAFC) background, bold text
- **Alternating rows:** Optional, light (#F7FAFC) every other row
- **Borders:** Light (#E2E8F0), horizontal only (no vertical gridlines)
- **Alignment:** Text left, numbers right, headers match their column

### Charts
- **Bar/column charts:** Use primary palette in series order
- **Line charts:** 2px lines, circle markers at data points
- **Pie charts:** Avoid where possible — bar charts communicate comparisons better.
  When used, limit to 5 segments max.
- **Axis labels:** Gray (#718096), 9pt
- **Data labels:** On chart when space allows, legend otherwise
- **Background:** White, no gridlines (or very light #F7FAFC gridlines)

### Callout boxes
- **Info/note:** Surface background, left border in secondary blue
- **Success/improvement:** Surface background, left border in accent green
- **Warning:** Surface background, left border in amber
- **Critical:** Surface background, left border in danger red

## Deck / presentation styling

### Slide layout
- **Title slide:** Primary navy background, white text, centered
- **Section divider:** Primary navy background, white H1
- **Content slides:** White background, navy H2, body text below
- **Data slides:** White background, chart or table fills the space

### Slide rules
- **One idea per slide** — don't stack unrelated points
- **Maximum 6 bullet points per slide** — if more, split or restructure
- **Charts get their own slide** — don't crowd charts with text
- **Source citations** at bottom of each slide in small gray text
- **No decorative elements** — no clip art, no stock photos, no icons for the
  sake of icons. Visual elements carry data or they don't appear.
- **Slide numbers** in bottom right, small gray text

### Slide footer
`[Report title] | [Month Year] | Confidential` — in small gray text at bottom

## Logo and branding
- **No logo** in default styling. When the operator adds a brand guide with a logo,
  it goes in the standard position (top left of slides, header of reports).
- **No watermarks**, no "Powered by" marks, no agent attribution in deliverables.
- **"Monarch"** does not appear as branding in client-facing output. It's the agent's
  name, not a brand to display.

## When to override
- Client brand guide uploaded to project → use their colors, fonts, logo
- Company-wide template provided → use its styling
- Blueprint from template-learn → follow its visual conventions
- This file → fallback for everything else
