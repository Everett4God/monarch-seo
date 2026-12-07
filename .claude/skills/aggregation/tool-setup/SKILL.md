---
name: tool-setup
description: Discover and configure SEO tool connections — MCP connectors, APIs, browser access, and export workflows. Run during initial setup or when adding a new tool.
---

# Tool Setup

## When to use
- During initial Monarch setup (after SETUP.md is configured)
- When adding a new tool or data source
- When the user says "connect [tool]" or "set up [tool]"
- When a skill needs data from a tool that isn't connected yet

## Connector reference
This skill walks users through setting up all connectors listed in `CONNECTORS.md`.
Always read that file for the current list of recommended connectors, MCP options,
API alternatives, and fallback methods.

## Process

### 1. Discover what's available
Check what the user has access to:
- Ask: "What SEO tools does your team use?" (if not already listed in SETUP.md)
- Check for installed MCP connectors in the current environment
- Check for available MCP connectors that could be installed
- Reference `references/tools/` for tools we have documentation for

### 2. For each tool, find the best connection method
Check in this order (most automated first):

**A. MCP connector available?**
- Check if already installed and working
- If available but not installed, walk through installation:
  1. Where to find it (Claude Desktop settings, marketplace, or manual install)
  2. How to authenticate
  3. How to verify it works (run a test query)
- Document the connection in the project

**B. API access possible?**
- Does the tool have an API?
- Does the user's plan include API access?
- Walk through API key setup if applicable
- Note rate limits and usage costs

**C. Browser access?**
- Can the tool be accessed via web UI?
- Is Claude in Chrome or built-in browser available?
- Walk through login and verify access
- Note any limitations (some tools block automated access)

**D. Manual export (fallback)**
- Document the exact export steps from `references/tools/[tool].md`
- Create a quick-reference card the user can follow each time
- Note which skills need which exports, so the user knows what to pull

### 3. Test each connection
For every connected tool:
- Pull a small test dataset
- Verify the data looks correct
- Confirm the user can see it working

### 4. Document the configuration
Update the project with:
- Which tools are connected and how
- Any API keys or authentication notes (never store credentials in files)
- Which tools require manual export and what the user needs to do
- A quick-reference summary: "For monthly reports, you'll need to export X from Y"

### 5. Map tools to skills
Show the user which skills use which tools:

```
Monthly report → GSC (performance data) + GA4 (traffic/conversions) + SEMrush (rankings)
Content briefs → SEMrush (keyword data) + GSC (current performance)
Technical audit → Screaming Frog (crawl) + GSC (index coverage + CWV)
News brief → Web search (automated, no tool needed)
```

## Adding a new tool

When a tool isn't in `references/tools/`:
1. Ask what data the tool provides and what the team uses it for
2. Determine the best connection method
3. Create a new tool reference file in `references/tools/[tool-name].md` following
   the existing format (what it provides, connection methods, export steps, which
   skills use it, notes)
4. Update `references/tools/README.md` to include the new tool

## Common tool stack configurations

### Enterprise SEO team
GSC + GA4 + SEMrush + Screaming Frog + Lumar/DeepCrawl + BrightEdge/Conductor

### Mid-market / agency
GSC + GA4 + SEMrush or Ahrefs + Screaming Frog

### Small team / in-house
GSC + GA4 + Screaming Frog (free tier)

## Rules
- **Never store credentials in project files.** API keys and passwords go in environment
  variables or the user's secure storage.
- **Test before trusting.** Always verify a connection works with real data before marking
  it as configured.
- **Document the manual fallback.** Even for tools with MCP/API, document the manual
  export steps in case the connection breaks.
- **Don't assume tools are available.** A skill that needs SEMrush data should gracefully
  handle the case where SEMrush isn't connected — ask the user to provide the data
  manually or suggest alternatives.
