<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
  <img alt="Monarch SEO" src="assets/banner-light.svg" width="100%">
</picture>

# Monarch SEO

<!-- site:intro -->
An AI SEO agent that runs in Claude Code or Claude Desktop Projects. Ask for the work in plain English and it picks the right one of its 34 skills: keyword research, content strategy, technical audits and reporting.
<!-- /site:intro -->

**[everett4god.com/monarch-seo](https://everett4god.com/monarch-seo/)** - learn more about Monarch SEO.

It works with your team's existing templates and gets better the more you use it.

## Prerequisites

- **Git** -- [git-scm.com/downloads](https://git-scm.com/downloads)
- **Python 3.10+** -- needed for the helper scripts that cut token use (see [docs/helper-scripts.md](docs/helper-scripts.md)), the Projects setup generator, and Python-based MCP servers such as Google's GA4 MCP
- **Claude Code** (Option A) or **Claude Desktop** (Option B)

### Installing Python

**macOS / Linux:**

```bash
# macOS (Homebrew)
brew install python

# Ubuntu / Debian
sudo apt install python3
```

**Windows -- install from python.org, not the Microsoft Store.** The Microsoft Store version can have PATH and permissions issues that break scripts silently.

```powershell
# Download and install from python.org (check "Add to PATH" during install)
winget install Python.Python.3.12
```

Verify it works:

```bash
python3 --version   # macOS / Linux
python --version    # Windows
```

## Quick start

**[Interactive setup guide](https://everett4god.com/monarch-seo/setup)** - walks you through it step by step.

Or follow the instructions below. Monarch runs in **Claude Code** (CLI, desktop, IDE) or **Claude Desktop Projects** (chat only). Pick whichever fits your team.

### Option A: Claude Code (recommended)

<!-- site:option-a -->
CLI, desktop app or IDE extension. Clone the repo, create a client project, run `claude`, and all 34 skills load.
<!-- /site:option-a -->

```bash
cd ~   # clone into your home folder; the PATH line below expects ~/monarch-seo
git clone https://github.com/Everett4God/monarch-seo.git
cd monarch-seo

# Add the launcher to your PATH (one-time setup)
# Linux, or Git Bash on Windows:
echo 'export PATH="$HOME/monarch-seo/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
# macOS (zsh is the default shell), use ~/.zshrc instead:
# echo 'export PATH="$HOME/monarch-seo/bin:$PATH"' >> ~/.zshrc && source ~/.zshrc
# Windows PowerShell (user PATH, no admin needed), then open a new terminal:
# [Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path", "User") + ";$env:USERPROFILE\monarch-seo\bin", "User")

# Create a client and start working
monarch --new acme-corp
```

Or if you prefer the manual way:

```bash
bin/init-client acme-corp
cd clients/acme-corp
claude
```

Once the launcher is on your PATH, daily usage is just:

```bash
monarch acme-corp          # open an existing client
monarch --new summit-dental # create a new client and open it
monarch                    # list all your clients
```

Each client lives inside the Monarch tree and inherits all skills automatically:

```
monarch-seo/
├── CLAUDE.md                 # Core agent (inherited by all clients)
├── .claude/skills/           # 34 skills (inherited by all clients)
├── clients/
│   └── acme-corp/
│       ├── CLAUDE.md         # Client-specific overrides
│       ├── client-info.md    # Fill this in
│       ├── style-feedback.md # Your corrections, loaded every session
│       ├── blueprints/       # Learned templates and their usage log
│       └── data/             # Exports, working data and saved drafts
```

**On Windows:**

- Install Claude Code from PowerShell with `irm https://claude.ai/install.ps1 | iex`
  (no administrator rights needed), open a new terminal, and check it with
  `claude --version`.
- If Windows says `'claude' is not recognized`, its folder isn't on your PATH yet.
  When the Environment Variables window is blocked by your admin, add it to your
  user PATH from PowerShell instead, then open a new terminal:

  ```powershell
  [Environment]::SetEnvironmentVariable("Path", [Environment]::GetEnvironmentVariable("Path", "User") + ";$env:USERPROFILE\.local\bin", "User")
  ```

  Then check it with `claude --version` and `where.exe claude`.

- Install [Git for Windows](https://git-scm.com/downloads/win) for `git clone` and
  Git Bash. `monarch` and `bin/init-client` are bash scripts, so PowerShell can't
  run them: use Git Bash (the `~/.bashrc` PATH line above works there), or ask
  Claude Code to run them. To open an existing client from PowerShell, `cd` into
  `monarch-seo\clients\<name>` and run `claude`.
- If `python` isn't found after installing it, use the same user PATH command with
  Python's install folder in place of `.local\bin`.
- Python on Windows runs as `python` or `py`, not `python3`.

#### Helper script setup (one time)

Monarch's helper scripts read pages, crawl exports, Search Console and GA4
exports, and Google's speed data for Claude, so far less raw data goes into the
conversation. Most of them need nothing beyond Python. Two optional pieces make
the rest work:

**1. Page rendering (Playwright).** Lets `fetch-page.py` see JavaScript-rendered
content. Without it, pages are read as source HTML only.

```bash
cd ~/monarch-seo
pip install -r requirements.txt
python3 -m playwright install chromium   # python on Windows
```

**2. A Google API key for PageSpeed Insights and the Chrome UX Report.** One
free key covers both. PageSpeed works without a key on a shared quota that is
often used up; CrUX field data always needs one.

1. Go to [console.cloud.google.com](https://console.cloud.google.com/) and
   create or pick a project.
2. In **APIs & Services > Library**, enable **PageSpeed Insights API** and
   **Chrome UX Report API**.
3. In **APIs & Services > Credentials**, choose **Create credentials > API key**.
4. Edit the key and, under **API restrictions**, restrict it to those two APIs.
5. Save it on your computer as `MONARCH_GOOGLE_KEY`, then open a new terminal:

```bash
# macOS (zsh)
echo 'export MONARCH_GOOGLE_KEY="paste-your-key"' >> ~/.zshrc
# Linux, or Git Bash on Windows
echo 'export MONARCH_GOOGLE_KEY="paste-your-key"' >> ~/.bashrc
```

```powershell
# Windows PowerShell (user scope, no admin needed)
[Environment]::SetEnvironmentVariable("MONARCH_GOOGLE_KEY", "paste-your-key", "User")
```

Keep the key out of the repo and out of client files. If your company manages
Google Cloud, ask IT whether you can create a project and key. See
[docs/helper-scripts.md](docs/helper-scripts.md) for what each script does.


### Option B: Claude Desktop Projects (no CLI)

<!-- site:option-b -->
Chat only, no terminal. Paste `SETUP-projects.md` into a project's instructions and fill in the client section.
<!-- /site:option-b -->

1. Open `SETUP-projects.md` in a text editor and copy everything
2. Create a new project in Claude Desktop, name it after your client
3. Paste into the project instructions
4. Fill in the **Your Client** section at the top

That's it. All 34 skills are baked into the instructions.

If the repo updates, re-run `python3 build/generate-projects-setup.py` (`python` on Windows) and re-paste.

## First things to do

**Teach it your templates.** This is the big one. Upload a completed deliverable - a monthly report, a content brief, whatever your team produces - and say **"learn this template."** Monarch will match your format exactly from then on. Do this before producing anything.

<!-- site:connect-tools -->
**Connect your tools.** Say **"set up tools"** and Monarch walks you through connecting Google Search Console, GA4, SEMrush/Ahrefs, Screaming Frog, and anything else you use.

No tools connected yet? That's fine. Monarch gives you exact click-by-click export steps for whatever data it needs. Connect tools whenever you're ready.
<!-- /site:connect-tools -->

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
Every deliverable gets a delivery check before you see it: a Bulletproof triage of
each claim and number, an Unslopify pass, a script check for banned wording and
unsourced numbers (Claude Code), and a short check block at the end that shows what
was checked. Say "skip checks" to leave them off one deliverable.

- **"Bulletproof this"** - runs the full gauntlet on every claim, not just the triage
- **"Unslopify this"** - strips AI slop and filler from any text you paste in
- **"Learn this template"** - teach Monarch your format
- **"Improve this template"** - evidence-based suggestions after repeated use

## How it handles data

Every skill works with whatever you have:

<!-- site:data-sources -->
1. **Live connectors**: MCP servers pull the data automatically.
2. **API access**: Used when you have keys set up.
3. **Manual exports**: Monarch gives you click-by-click steps to pull the export it needs.
<!-- /site:data-sources -->

<!-- site:data -->
You don't need every tool connected on day one. Every data skill checks what's connected before it starts, says what it's working from, and ends with a Data sources line naming each source. Say "set up tools" and Monarch walks you through Google Search Console, GA4, SEMrush or Ahrefs, Screaming Frog, PageSpeed Insights and more.
<!-- /site:data -->

## Making it yours

<!-- site:persona -->
**Persona.** Monarch ships with a default voice: confident, composed and precise, with every recommendation framed as an objective and a payoff. Edit `PERSONA.md` to change it, keeping its five sections.

The persona is commentary, never content. When voice and accuracy pull apart, the answer wins.
<!-- /site:persona -->

<!-- site:templates -->
**Templates.** Upload a finished deliverable, like a monthly report or a content brief, and Monarch builds a blueprint of its format. Every later run of that deliverable follows the blueprint, and each one is logged, so "improve this template" works from what you actually sent.
<!-- /site:templates -->

<!-- site:corrections -->
**Style feedback.** When you correct its wording, Monarch saves the fix to `style-feedback.md` in that client's project, and loads it at the start of every session, so the correction sticks.
<!-- /site:corrections -->

<!-- site:one-client -->
**One client per project.** Each client gets an isolated folder with its own client info, blueprints, style feedback and data, so client work never mixes.
<!-- /site:one-client -->

## The skills (all 34)

| Category | Skills |
|---|---|
| **Core** | bulletproof, search-status, monarch-tasks, feed-update, page-reader, writing-style, unslopify, monarch-help, monarch, monarch-update, monarch-schedule |
| **Technical** | gsc-regex, schema-generator, redirect-mapper, technical-audit, screaming-frog-reader, backlink-analysis, log-file-analysis, hreflang |
| **Content** | keyword-research, serp-analysis, competitor-analysis, content-brief, title-meta-optimizer, content-gap, internal-linking, cannibalization-audit, local-seo |
| **Reporting** | monthly-report, seo-news-brief, seo-report, algorithm-update |
| **Aggregation** | tool-setup, template-learn |

Type `/monarch` for the full skill menu, or just describe what you need.

## Updating

Each time `monarch` starts, it checks GitHub for a newer release and prints one line if there is one. Run `monarch --update` to get it, and the next start shows a short list of what's new in that release, once. The update only fast-forwards, so it stops and tells you if you've changed Monarch's own files. The check takes at most 3 seconds, runs at most every 6 hours, and stays quiet when you're offline. To turn it off, set `MONARCH_NO_UPDATE_CHECK=1` or create an empty file named `.no-update-check` in the Monarch folder.

Inside Claude Code you can also tell Monarch **"pull the latest updates"** and it'll run `git pull` for you, or type `! git pull` in the input box.

<!-- site:update-notes -->
New skills load on the next conversation. Client directories live inside `clients/` (gitignored), so updates never touch your client data.

On Claude Desktop Projects, re-copy the latest `SETUP-projects.md` and paste it into the project instructions again. Your blueprints are kept separately.
<!-- /site:update-notes -->

If you work from a clone, you can also rebuild `SETUP-projects.md` yourself after pulling:

```bash
python3 build/generate-projects-setup.py
```

## License

MIT
