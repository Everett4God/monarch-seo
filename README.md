# Monarch SEO Agent

An AI-powered SEO assistant for Claude Desktop. Monarch handles keyword research, content
strategy, technical SEO, reporting, and more — all through plain conversation.

---

## Setup (5 minutes, no technical knowledge needed)

### Step 1: Download the repo

Click the green **Code** button at the top of this page, then click **Download ZIP**.
Unzip it somewhere you'll remember (like your Desktop or Documents folder).

### Step 2: Create a new project in Claude Desktop

1. Open the Claude Desktop app
2. In the sidebar, click **Projects**
3. Click **Create Project**
4. Name it after your client (e.g., "Acme Corp SEO")

### Step 3: Add Monarch to the project

1. Open the `SETUP.md` file from the folder you downloaded (open it with any text
   editor — TextEdit, Notepad, or even right-click → Open With → your browser)
2. Select all the text and copy it
3. In your Claude project, click **Set project instructions**
4. Paste the entire contents of `SETUP.md`
5. Find the section at the top labeled **Your Client** and fill in the blanks — your
   company name, website, competitors, etc. Delete any lines that don't apply.
6. Save

### Step 4: Add your style guide, templates, and scope (optional but recommended)

In your project, you'll see sections for:

- **Brand & style guide** — Fill in voice, terminology, formatting rules. If the client
  has a brand guide document, upload it to the project.
- **Scope of work** — Fill in what's in scope, out of scope, deliverables, and KPIs.
  Monarch will stay within these boundaries and flag when something falls outside.
- **Output templates** — If you have existing formats for reports, briefs, or audits,
  upload them to the project. Name them like `template-monthly-report.md`. Monarch will
  use them instead of its defaults.

You don't need all of these on day one. Add what you have now and fill in the rest later.

### Step 5: Connect your tools

In a new conversation inside your project, say **"set up tools"** and Monarch will walk
you through connecting your SEO tools.

It will check for the best connection method for each tool:
- **Live connectors** (MCP) — automatic data when available
- **API access** — for tools with APIs your plan supports
- **Browser access** — for tools with web interfaces
- **Manual export** — Monarch gives you exact click-by-click steps

Common tools to connect: Google Search Console, Google Analytics (GA4), SEMrush, Ahrefs,
Screaming Frog. You don't need all of these to start — Monarch adapts to what's available.

### Step 6: Start working

Monarch is ready. Just ask for what you need in plain English.

---

## What can Monarch do?

You don't need to memorize commands. Just describe what you need. But if you want a quick
reference, type **"monarch help"** in any conversation and Monarch will walk you through
everything it can do.

Here are some examples of things you can ask:

### Content
- "Analyze the search results for [keyword]"
- "Write a content brief for a blog post about [topic]"
- "Optimize these page titles and meta descriptions: [list]"
- "What content gaps do we have compared to [competitor]?"
- "Suggest internal links for our [topic] pages"
- "Are any of our pages cannibalizing each other for [keyword]?"

### Technical
- "Generate schema markup for our [page type] page"
- "Build a redirect map — here are the old URLs and new URLs"
- "Run through a technical SEO checklist for [site]"

### Reporting
- "Write this month's SEO report — here are the numbers"
- "Break down the latest Google algorithm update"

### Data
- "Pull together the keyword data from [source]"
- "Organize this export from [tool]"

---

## Customizing Monarch

### Change the persona
Monarch has a default personality — strategic, confident, concise. If you'd rather have a
different style, edit the **Persona** section in your project instructions. Or delete it
entirely for a neutral assistant voice.

### Add templates
The `templates/` folder has subfolders for each skill category. Drop your own output
templates there and Monarch will use them instead of the defaults.

---

## Need help?

Type **"monarch help"** in any Monarch conversation. It knows what it can do and will
explain it in plain language.
