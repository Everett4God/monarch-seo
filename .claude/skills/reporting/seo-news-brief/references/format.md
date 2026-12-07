# Output Format and Style

## Per-item format

Every item uses this exact structure. For text output, copy as-is. For PowerPoint, map
each field to the corresponding slide element.

```
**N. [Headline] | Topic: [Category] | Source: [Primary source], [Mon DD, YYYY]**

Summary
[One or two sentences. What happened, who said it, when. Under 50 words.]

Impact
[A few sentences to a short paragraph. The team's commentary on why it matters to a
client site. Specific mechanics, numbers, and caveats. This is where the original
thinking lives.]

Next Steps
[Two to four sentences. What the client or the SEO team should actually do. Concrete
and prioritized.]

Links
[Primary source label]: [URL]
[Secondary source label]: [URL]
```

## Topic categories
Pick from this list. Combine two with a slash when needed.

- Algorithm Updates
- Spam Policy
- Search Console
- AI Overviews
- AI Mode
- SERP Layout
- Technical SEO
- Measurement
- Local
- Research Tools
- Policy and Regulation

## Style rules

Read the client/project style guide (from SETUP.md or project instructions) first. The
rules below are defaults; client style preferences override them.

- **Precise but not stiff.** Reads like a sharp colleague explaining it, not a press
  release and not a blog intro.
- **Summary fits a slide without trimming:** under 50 words.
- **Impact leads with the mechanism,** then the consequence, then the caveat. Numbers
  with their units and source. Say what the platform did not say when that is the point.
- **Next Steps are verbs.** Audit, compare, annotate, confirm, prepare. Say what to
  check first.
- **No hedging filler:** "it remains to be seen", "only time will tell". If something
  is unknown, say the platform has not said.
- **Avoid** "genuinely", "honestly", and "game-changer". Avoid stacked adjectives.
- **Capitalization:** "AI Overviews", "AI Mode", "Search Console" (not "GSC") on first
  use.
- **Dates:** Mon DD, YYYY. Times in ET when a rollout start or end matters.
- **Quotes:** No quote longer than 15 words, no more than one quote per source.

## PowerPoint slide mapping

When building a deck, map the format to slides as follows:

**Title slide:**
- Brief title: "[Month Year] SEO News Brief"
- Subtitle: team/client name from project config

**Per-item slide (one per news item):**
- Slide title: The headline
- Subtitle or tag: Topic category + Source + Date
- Body: Summary, Impact, Next Steps as structured text blocks
- Footer or notes: Links

**Closing slide:**
- Sourcing caveats from the closing note
- "Prepared by [team name]" if available from project config
