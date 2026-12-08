# Monarch SEO Agent

An AI-powered SEO assistant that handles keyword research, content strategy, technical
SEO, reporting, and more — all through plain conversation. Works with your team's
existing templates and improves them over time.

---

## Two ways to install

Monarch works in **Claude Code** (CLI, desktop app, or IDE extensions) and in
**Claude Desktop Projects** (the chat-only interface). Pick whichever your team uses.

---

## Option A: Claude Code (recommended)

Best for: power users, CLI workflows, teams with technical comfort. Full skill
invocation, file access, and tool connectors.

### Step 1: Clone the repo

```bash
git clone <repo-url> monarch-seo
cd monarch-seo
```

### Step 2: Create a client project

Each client gets its own isolated project directory with client-specific data,
blueprints, and style feedback. Use the included setup script:

```bash
bin/init-client acme-corp ~/clients
```

This creates a ready-to-use project directory:

```
~/clients/acme-corp/
├── .claude/
│   └── settings.json        # Project settings
├── CLAUDE.md                 # Client-specific instructions
├── client-info.md            # Client profile (fill this in)
├── style-feedback.md         # Writing corrections (auto-populated)
├── blueprints/               # Learned templates
└── data/                     # Exports and working data
```

### Step 3: Start Claude Code from the monarch-seo repo

```bash
cd monarch-seo
claude
```

Skills load automatically from `.claude/skills/`. When working on a specific
client, reference their project directory for client-specific context.

**One client per project directory.** Never mix client data across directories.
Client data stays inside their project — never shared, never referenced from
another client's work.

### Step 4: Teach it your templates

Upload a completed example of any deliverable you produce — monthly report, content
brief, audit, deck — and say **"learn this template."** Monarch analyzes the format
and builds a blueprint it follows exactly from then on.

This is the most important step. Do it before producing any deliverables. Blueprints
are saved to the client's `blueprints/` directory.

### Step 5: Connect your tools

Say **"set up tools"** and Monarch walks you through connecting your SEO tools.
Recommended: Google Search Console, GA4, SEMrush or Ahrefs, Screaming Frog,
PageSpeed Insights. Playwright is bundled for page rendering.

### Step 6: Start working

Skills are available automatically. Ask for what you need in plain English, or
invoke a skill by name (e.g., `/technical:technical-audit`).

---

## Option B: Claude Desktop Projects (no CLI needed)

Best for: non-technical users, teams that only use the Claude Desktop chat interface.
All skill logic is provided as project instructions — no file system access needed.

### Step 1: Generate the Projects setup file

If you have Claude Code available (even just once), run:

```bash
cd monarch-seo
python3 build/generate-projects-setup.py
```

This produces `SETUP-projects.md` — a single file with all skill logic inlined.
The generator auto-compacts when the output exceeds the Projects character limit
(~200K), stripping output format examples while preserving all process rules and
behavioral instructions. Force compact mode with `--compact`.

If you don't have CLI access, use the pre-generated `SETUP-projects.md` included
in the repo.

### Step 2: Create a new project in Claude Desktop

1. Open the Claude Desktop app
2. In the sidebar, click **Projects**
3. Click **Create Project**
4. Name it after your client (e.g., "Acme Corp SEO")

### Step 3: Add Monarch to the project

1. Open `SETUP-projects.md` with any text editor (TextEdit, Notepad, or your browser)
2. Select all the text and copy it
3. In your Claude project, click **Set project instructions**
4. Paste the entire contents
5. Find the **Your Client** section at the top and fill in the blanks
6. Save

### Step 4: Add your style guide, templates, and scope (optional but recommended)

In your project instructions, you'll see sections for:

- **Brand & style guide** — Fill in voice, terminology, formatting rules. If the
  client has a brand guide document, upload it to the project.
- **Scope of work** — Fill in what's in scope, out of scope, deliverables, and KPIs.
- **Output templates** — Upload a completed deliverable and say "learn this template."
  Monarch analyzes the format and builds a blueprint. Save the blueprint file back to
  the project.

### Step 5: Connect your tools

Say **"set up tools"** and Monarch walks you through connecting whatever SEO tools
you have:
- **Live connectors** (MCP) — automatic data when available
- **API access** — for tools with APIs
- **Manual export** — Monarch gives you exact click-by-click steps to pull the data

You don't need all tools on day one. Monarch adapts to what's available.

### Step 6: Start working

Just ask for what you need. Monarch knows all its skills and will select the right
one based on your request. Type **"monarch help"** for a full capability guide.

---

## Keeping Projects in sync

When skills are updated in the repo, re-run the generator to update the Projects
version:

```bash
python3 build/generate-projects-setup.py
```

Then replace the project instructions in Claude Desktop with the new
`SETUP-projects.md`. Your client info, blueprints, and style feedback are stored
separately in the project and won't be lost.

---

## What can Monarch do?

Type **"monarch help"** in any conversation for the full guide. Quick examples:

### Content
- "Build a keyword map for [site/section]"
- "Analyze the search results for [keyword]"
- "Tell me everything about [competitor]'s SEO strategy"
- "Write a content brief for a blog post about [topic]"
- "Optimize these page titles and meta descriptions: [list]"
- "What content gaps do we have compared to [competitor]?"
- "Find internal linking opportunities on these pages"
- "Check for cannibalization on [keyword group]"
- "Run a local SEO audit for [business]"

### Technical
- "Run a technical audit on [site]"
- "Generate schema markup for our [page type] page"
- "Build a redirect map — here are the old URLs and new URLs"
- "Analyze our backlink profile — here's the Ahrefs export"
- "Analyze our server logs for crawl behavior"
- "Generate hreflang tags for our international pages"

### Reporting
- "Write this month's SEO report — here are the numbers"
- "Build the news brief for [month]"
- "Break down the latest Google algorithm update"

### Quality
- "Bulletproof this" — verify every claim in a document
- "Unslopify this" — clean up a sloppy deliverable
- "Learn this template" — teach Monarch your format
- "Improve this template" — suggest evidence-based improvements

---

## Customizing Monarch

### Change the persona
Monarch has a default personality — strategic, confident, concise. Edit `PERSONA.md`
(Claude Code) or the Persona section in your project instructions (Projects) to change
the voice. Keep the five sections: Identity / Voice / Habits / Never / Override.

### One client per project
Keep client data isolated. In Claude Code, use separate project directories. In
Projects, create one project per client. Never mix client data across projects.

---

## Need help?

Type **"monarch help"** in any Monarch conversation.
