<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Monarch SEO" src="assets/banner-light.svg" width="100%">
</picture>

# Monarch SEO

An AI SEO agent that actually knows what it's doing. Keyword research, content strategy, technical audits, reporting - 33 skills that handle real SEO work, not just generic advice. Tell it what you need in plain English and it picks the right workflow.

**[everett4god.com/monarch-seo](https://everett4god.com/monarch-seo/)** - learn more about Monarch SEO.

It works with your team's existing templates and gets better the more you use it.

## Quick start

**[Interactive setup guide](https://everett4god.com/monarch-seo/setup)** - walks you through it step by step.

Or follow the instructions below. Monarch runs in **Claude Code** (CLI, desktop, IDE) or **Claude Desktop Projects** (chat only). Pick whichever fits your team.

### Option A: Claude Code (recommended)

```bash
git clone https://github.com/Everett4God/monarch-seo.git
cd monarch-seo

# Set up a client project
bin/init-client acme-corp ~/clients

# Start working
claude
```

Each client gets an isolated directory:

```
~/clients/acme-corp/
├── .claude/settings.json     # Project settings
├── CLAUDE.md                 # Client instructions
├── client-info.md            # Fill this in
├── style-feedback.md         # Auto-populated as you go
├── blueprints/               # Learned templates
└── data/                     # Exports and working data
```

### Option B: Claude Desktop Projects (no CLI)

1. Open `SETUP-projects.md` in a text editor and copy everything
2. Create a new project in Claude Desktop, name it after your client
3. Paste into the project instructions
4. Fill in the **Your Client** section at the top

That's it. All 31 skills are baked into the instructions.

If the repo updates, re-run `python3 build/generate-projects-setup.py` and re-paste.

## First things to do

**Teach it your templates.** This is the big one. Upload a completed deliverable - a monthly report, a content brief, whatever your team produces - and say **"learn this template."** Monarch will match your format exactly from then on. Do this before producing anything.

**Connect your tools.** Say **"set up tools"** and Monarch walks you through it. Supports Google Search Console, GA4, SEMrush/Ahrefs, Screaming Frog, PageSpeed Insights, and more. No tools? No problem - Monarch will tell you exactly how to pull the export it needs, step by step.

## What it can do

Just ask for what you need. Monarch picks the right skill automatically, or you can call one by name.

### Content
- "Build a keyword map for [site/section]"
- "Tell me everything about [competitor]'s SEO strategy"
- "Write a content brief for [topic]"
- "Optimize these titles and metas: [list]"
- "What content gaps do we have vs [competitor]?"
- "Find internal linking opportunities on these pages"
- "Check for cannibalization on [keyword group]"
- "Run a local SEO audit for [business]"
- "Analyze the SERPs for [keyword]"

### Technical
- "Run a technical audit on [site]"
- "Generate schema markup for our [page type] page"
- "Build a redirect map - here are the old and new URLs"
- "Analyze our backlink profile - here's the Ahrefs export"
- "Analyze our server logs for crawl behavior"
- "Generate hreflang tags for our international pages"
- "Build a GSC regex filter for [pattern]"

### Reporting
- "Write this month's SEO report - here are the numbers"
- "Build the news brief for [month]"
- "Break down the latest Google algorithm update"

### Quality checks
- **"Bulletproof this"** - attacks every claim for truth and accuracy
- **"Unslopify this"** - strips AI slop and filler from any deliverable
- **"Learn this template"** - teach Monarch your format
- **"Improve this template"** - evidence-based suggestions after repeated use

## How it handles data

Every skill works with whatever you have:

1. **Live connectors** (MCP servers) - pulls data automatically
2. **API access** - when you've got keys set up
3. **Manual exports** - Monarch gives you exact click-by-click steps

You don't need everything connected on day one. Monarch adapts.

## Making it yours

**Persona.** Monarch ships with a default voice - confident and strategic. Edit `PERSONA.md` to change it. Keep the five sections (Identity / Voice / Habits / Never / Override).

**Templates.** The first time you say "learn this template" with a completed deliverable, Monarch builds a blueprint. Every future run matches that format. Your team's style, not a default.

**Style feedback.** When you correct Monarch's writing, it saves the correction to `style-feedback.md` and never makes the same mistake again. Persistent across sessions.

**One client per project.** Always. Never mix client data across projects or directories.

## The skills (all 31)

| Category | Skills |
|---|---|
| **Core** | bulletproof, search-status, monarch-tasks, feed-update, page-reader, writing-style, unslopify, monarch-help, monarch, monarch-update |
| **Technical** | gsc-regex, schema-generator, redirect-mapper, technical-audit, screaming-frog-reader, backlink-analysis, log-file-analysis, hreflang |
| **Content** | keyword-research, serp-analysis, competitor-analysis, content-brief, title-meta-optimizer, content-gap, internal-linking, cannibalization-audit, local-seo |
| **Reporting** | monthly-report, seo-news-brief, seo-report, algorithm-update |
| **Aggregation** | tool-setup, template-learn |

Type `/monarch` for the full skill menu, or just describe what you need.

## Updating

Just tell Monarch **"pull the latest updates"** and it'll run `git pull` for you. Or type `! git pull` in the input box to run it yourself. New skills and improvements load on the next conversation.

Your client directories and style feedback aren't in the repo, so updates never touch your local work.

If you're using Claude Desktop Projects, also re-run the generator after pulling and re-paste the output:

```bash
python3 build/generate-projects-setup.py
```

## License

MIT
