# Monarch House Style

The Monarch visual identity. Industrial, utilitarian, built to read fast under
pressure. Panel-and-plating construction, stencil-style labels, high-contrast data
readouts, hazard and callout markers where they earn their place.

This is both the default style and the operator's personal styling. When the operator
uploads a client brand guide, that guide overrides these rules for client-facing
output. Internal work and anything without a client guide uses Monarch.

---

## Palette

### Core hull
| Role | Hex | Name | Use |
|---|---|---|---|
| Hull | #2D3436 | Gunmetal | Primary background, slide backgrounds, panel fills |
| Plate | #3D4F5F | Slate plate | Secondary panels, card backgrounds, table headers |
| Stripe | #FFFFFF | White stripe | Primary text on dark, divider lines, panel edges |
| Undercoat | #DFE6E9 | Primer gray | Body text on light, secondary labels |

### Accent plating
| Role | Hex | Name | Use |
|---|---|---|---|
| Primary accent | #00B4D8 | Teal-blue | Headings on light bg, links, chart primary, active states |
| Bright accent | #48CAE4 | Ice plate | Hover states, secondary chart line, highlighted data |

### Signal colors (HUD markers)
| Role | Hex | Name | Use |
|---|---|---|---|
| Positive | #00E676 | Green signal | Improvements, upward trends, passed checks |
| Caution | #FFD600 | Amber signal | Warnings, attention items, conditional status |
| Critical | #FF1744 | Red signal | Declines, failures, critical issues |
| Neutral | #90A4AE | Gray signal | Unchanged, N/A, informational |

### Chart series (ordered)
1. #00B4D8 (teal-blue)
2. #00E676 (green signal)
3. #FFD600 (amber signal)
4. #48CAE4 (ice plate)
5. #FF1744 (red signal)
6. #90A4AE (gray signal)
7. #3D4F5F (slate plate)

High contrast between adjacent colors. All pass WCAG AA against both Hull and
White backgrounds.

---

## Typography

### Font stack
- **Headings:** "Barlow Condensed" (Google Fonts, free) → "Arial Narrow" →
  system sans-serif. Uppercase for H1 and H2. Condensed face gives the
  stencil-label feel without a decorative font.
- **Body:** "Barlow" (Google Fonts, free) → "Segoe UI" → system sans-serif.
  Regular weight, sentence case.
- **Data / monospace:** "JetBrains Mono" (free, OFL) → "Consolas" → system
  monospace. Used in tables, data callouts, code blocks, metric readouts.
- **Labels / stencil:** Headings font, uppercase, letter-spacing +0.08em.
  For section markers, status tags, and category labels.

### Sizes
| Level | Size | Weight | Transform | Tracking |
|---|---|---|---|---|
| H1 - title | 28pt | 700 | UPPERCASE | +0.05em |
| H2 - section | 20pt | 600 | UPPERCASE | +0.04em |
| H3 - subsection | 14pt | 600 | Sentence case | Normal |
| Body | 11pt | 400 | Sentence case | Normal |
| Data readout | 11pt mono | 500 | As-is | Normal |
| Label / tag | 9pt | 600 | UPPERCASE | +0.08em |
| Small / source | 8pt | 400 | Sentence case | Normal |

### Weight rules
- **Bold (700):** Titles only
- **Semi-bold (600):** Section headings, labels, table headers, emphasis
- **Regular (400):** Body text, descriptions
- **Never use Light/Thin** - illegible at small sizes on projectors and screens

---

## Report styling

### Page layout
- **Margins:** 0.75 inch all sides (tighter than standard - more data per page)
- **Line spacing:** 1.2
- **Paragraph spacing:** 8pt after
- **Background:** White (#FFFFFF) - reports print; dark backgrounds waste ink
- **Section dividers:** 2px Hull (#2D3436) horizontal rule, full width

### Panel blocks (callout boxes)
Used for key findings, recommendations, and status summaries. The report
equivalent of a HUD readout.

```
┌─────────────────────────────────────────────┐
│ ▎ SECTION LABEL                        [TAG]│
│                                              │
│  Content here. Data, findings, the point.    │
│                                              │
└─────────────────────────────────────────────┘
```

- **Border:** 1px Plate (#3D4F5F), all sides
- **Left accent bar:** 4px, color matches signal type:
  - Teal-blue (#00B4D8) - informational / standard
  - Green (#00E676) - positive finding
  - Amber (#FFD600) - caution
  - Red (#FF1744) - critical
- **Background:** White or very light (#F8F9FA)
- **Label:** Uppercase, Label style, top-left
- **Status tag:** Uppercase, 8pt, top-right, pill-shaped with signal color background

### Tables
- **Header row:** Plate (#3D4F5F) background, White stripe text, uppercase Label style
- **Body rows:** White background, Undercoat (#DFE6E9) text
- **Alternating rows:** Every other row gets #F8F9FA background
- **Borders:** 1px Undercoat horizontal only - no vertical gridlines
- **Alignment:** Text left, numbers right (monospace), headers match column
- **Metric columns:** Data font (JetBrains Mono / Consolas), right-aligned
- **Change indicators:** Green signal ▲ for improvements, Red signal ▼ for declines,
  Neutral - for unchanged. Arrow + number, monospace.

### Data readout blocks
For key metrics and KPIs. HUD-style number display.

```
┌──────────┐  ┌──────────┐  ┌──────────┐
│ SESSIONS │  │ CLICKS   │  │ AVG POS  │
│  12,847  │  │   3,219  │  │    4.2   │
│  ▲ +14%  │  │  ▼ -3%   │  │  ▲ -1.3  │
└──────────┘  └──────────┘  └──────────┘
```

- **Label:** Label style, Undercoat color
- **Value:** 24pt data font, White stripe (on dark) or Hull (on light)
- **Change:** 10pt data font, signal color, with directional indicator
- **Background:** Hull (#2D3436) for hero metrics, White for inline
- **Border:** 1px Plate, all sides
- **Layout:** Row of 3-5 tiles, equal width

### Charts
- **Bar/column:** Use chart series palette in order. 1px gap between bars.
  No rounded corners - flat industrial edges.
- **Line charts:** 2px lines, square markers (4px) at data points. No curves -
  straight line segments between points.
- **Area charts:** 15% opacity fill under line, same color
- **Axes:** Undercoat (#DFE6E9) color, 9pt body font
- **Gridlines:** Dashed, 1px, #F0F0F0 (barely visible) - horizontal only
- **Data labels:** On chart in data font when space allows, legend otherwise
- **Legend:** Below chart, Label style, horizontal layout
- **Background:** White, no border
- **No pie charts.** Bar charts communicate comparisons. If someone insists,
  max 5 segments, 2px white gap between segments.
- **No 3D effects.** Ever.
- **No gradients on data.** Flat fill only.

---

## Deck / presentation styling

### Slide backgrounds
- **Title slide:** Hull (#2D3436) full background
- **Section divider:** Hull (#2D3436) full background
- **Content slides:** White background with Hull left-edge bar (8px)
- **Data slides:** White background

### Title slide layout
```
┌────────────────────────────────────────────────┐
│                                                │
│          R E P O R T   T I T L E               │
│          ─────────────────────                  │
│          Client Name | Month Year              │
│                                                │
│                                                │
│  ▎ CONFIDENTIAL              [slide number]    │
└────────────────────────────────────────────────┘
```
- Title: H1 style, White stripe, centered
- Thin teal-blue (#00B4D8) horizontal rule under title
- Subtitle: Body font, Undercoat color
- Hull background

### Section divider
```
┌────────────────────────────────────────────────┐
│                                                │
│    ▎ 01                                        │
│      SECTION NAME                              │
│                                                │
└────────────────────────────────────────────────┘
```
- Section number: Teal-blue, 48pt data font
- Section name: H2 style, White stripe
- Hull background
- Teal-blue left accent bar

### Content slide
```
┌────────────────────────────────────────────────┐
│▎ SECTION LABEL           slide title      [04] │
│                                                │
│  • Point one with supporting data              │
│  • Point two                                   │
│  • Point three                                 │
│                                                │
│  [report title] | [month year]    CONFIDENTIAL │
└────────────────────────────────────────────────┘
```
- 8px Hull left-edge bar
- Section label: Label style, teal-blue, top-left
- Slide title: H3 style, Hull color
- Body: Body font, Hull color
- Slide number: Data font, Plate color, top-right
- Footer: 8pt, Undercoat color

### Slide rules
- **One idea per slide.** Complexity splits across slides, not into one.
- **Maximum 5 bullet points.** If more, split or restructure.
- **Charts get their own slide.** One chart, one insight callout, source citation.
- **Data readout tiles** at the top of data slides - the numbers before the narrative.
- **Hazard markers** (▲ ▼ ● ■) for status and change indicators, not emoji.
- **Source citations** in Small style, bottom of each slide, Undercoat color.
- **No clip art, stock photos, or decorative icons.** Visual elements carry data.
  Geometric shapes (bars, lines, tiles) are the decoration.
- **No transition animations.** Static slides.

### Slide footer
`[Report title] | [Month Year]` left-aligned, `CONFIDENTIAL` right-aligned.
Both in Small/Label style, Undercoat color.

---

## Hazard and status markers

Used inline and in tables to mark status without relying on color alone.

| Marker | Meaning | Color |
|---|---|---|
| ▲ | Improvement / increase | Green signal |
| ▼ | Decline / decrease | Red signal |
| ● | Active / current | Teal-blue |
| ○ | Inactive / deprecated | Gray signal |
| ■ | Blocked / critical | Red signal |
| ◆ | New / added | Teal-blue |
| ▎ | Section accent bar | Varies by signal type |
| - | No change / N/A | Gray signal |

Always pair the marker with text or a number. The marker reinforces; it doesn't
replace the information.

---

## Logo and branding
- **No logo** in Monarch house style. When the operator adds a client brand guide
  with a logo, it goes top-left on slides, header of reports.
- **No watermarks**, no "Powered by" marks, no agent attribution in deliverables.
- **"Monarch"** appears only as the style name in this file, never as branding
  in client-facing output.

## When to override
- Client brand guide uploaded to project → use their colors, fonts, logo, layout
- Company-wide template provided → use its styling
- Blueprint from template-learn → follow its visual conventions
- No guide provided → Monarch house style (this file)
