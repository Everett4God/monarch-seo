# Helper scripts

Monarch's helper scripts move heavy data work (page fetching, HTML parsing,
CSV crunching, API calls) out of the conversation. Each script runs on your
computer, saves the complete data to a file, and hands Claude a short JSON
summary. Claude works from the summary and opens the file only when it needs
an exact row. That cuts tokens without dropping data.

The scripts live inside the skills that use them. They need Claude Code (or
any session that can run commands). In a Claude Desktop Project the skills
skip them and work the old way.

## The scripts

| Script | Folder | What it reads | Needs |
|---|---|---|---|
| `fetch-page.py` | `.claude/skills/page-reader/scripts/` | One URL: source HTML and the rendered DOM | Playwright for the render (optional) |
| `psi-fetch.py` | `.claude/skills/page-reader/scripts/` | PageSpeed Insights API for one URL | Nothing; `MONARCH_GOOGLE_KEY` recommended |
| `crux-fetch.py` | `.claude/skills/page-reader/scripts/` | Chrome UX Report API for a URL or origin | `MONARCH_GOOGLE_KEY` |
| `wayback-fetch.py` | `.claude/skills/page-reader/scripts/` | Wayback Machine capture list for one URL | Nothing |
| `parse-sf-export.py` | `.claude/skills/technical/screaming-frog-reader/scripts/` | Screaming Frog CSV exports | Nothing |
| `gsc-export-parser.py` | `.claude/skills/reporting/monthly-report/scripts/` | Search Console Performance export (zip, folder or CSVs) | Nothing |
| `ga4-export-parser.py` | `.claude/skills/reporting/monthly-report/scripts/` | GA4 report CSV export | Nothing |

Every script prints its own usage with `--help`.

## Setup

Python 3.10 or newer is all most scripts need. They use only Python's
standard library.

Rendering pages in `fetch-page.py` also needs Playwright for Python:

```
pip install -r requirements.txt
python3 -m playwright install chromium
```

(On Windows, use `python` in place of `python3`.) Without Playwright,
`fetch-page.py` still runs but reads source HTML only, and its output says
rendering was not verified.

For PageSpeed Insights and CrUX, create one free API key in Google Cloud:

1. At console.cloud.google.com, create or pick a project.
2. In APIs & Services > Library, enable **PageSpeed Insights API** and
   **Chrome UX Report API**.
3. In APIs & Services > Credentials, choose Create credentials > API key.
4. Edit the key and restrict it to those two APIs.

Then save it for your user as `MONARCH_GOOGLE_KEY`:

```
# macOS / Linux (add to ~/.zshrc or ~/.bashrc)
export MONARCH_GOOGLE_KEY="your-key"

# Windows PowerShell (user scope, new terminals pick it up)
[Environment]::SetEnvironmentVariable("MONARCH_GOOGLE_KEY", "your-key", "User")
```

PSI works without a key, but the keyless quota is shared by everyone and is
often used up (HTTP 429). CrUX always needs a key.

## Running them

Claude runs the scripts for you when a skill calls for them. To run one by
hand:

```
python3 -I .claude/skills/page-reader/scripts/fetch-page.py https://example.com
```

From a client folder (`clients/<name>/`), the Monarch root is two levels up,
so the path starts with `../../.claude/skills/`.

`-I` runs Python in isolated mode, so nothing in the current folder can change
how the script behaves.

## Where the data goes

Each run writes one JSON file. Inside a client folder that has a `data/`
folder, it goes to `data/script-output/`; otherwise to `./script-output/`.
`--out <folder>` picks another place. `script-output/` is gitignored, and
client folders are gitignored already, so client data never gets committed.

## Output format

Every script prints the same shape:

```json
{
  "summary": { "...": "short, exact summary" },
  "full_data_path": "/absolute/path/to/the/complete/file.json",
  "row_count": 1247,
  "source_limits": "what the source itself caps or samples, or null"
}
```

On failure, `summary` is null and an `error` key says what went wrong.

The rules every script follows:

1. **Verbatim values.** Titles, URLs, status codes and metrics pass through
   as the source gave them. A position is `4.7`, not "about 5".
2. **Full data on disk.** The summary is the index; the file is the source of
   truth, with every affected row.
3. **Complete counts.** Lists in the summary are samples (top 25 by default,
   `--top` or `--sample` to change), but totals always count every row.
4. **Source limits flagged.** When the source caps or samples its data (the
   1,000-row Search Console export, a CrUX 28-day window, a crawl capped at
   500 URLs), `source_limits` says so, and the skill carries that note into
   the deliverable.

## What each one checks

- **fetch-page.py:** title, meta description, canonical, robots (meta and
  `X-Robots-Tag`), H1 to H6 tree, hreflang, word count, images and alt text,
  internal, external and nofollow links, JSON-LD and microdata, framework
  markers, redirects, and a source vs. rendered comparison with a bot risk
  rating. `--mobile` uses a phone user agent and viewport.
- **psi-fetch.py:** performance score, lab LCP, FCP, TBT, CLS, Speed Index and
  server response time, CrUX field p75 values with good / needs improvement /
  poor shares (URL or origin), and the top opportunities with their savings.
  `--strategy both` runs mobile and desktop.
- **crux-fetch.py:** p75 LCP, INP, CLS, FCP and TTFB with good / needs
  improvement / poor shares and the collection period. Falls back to the
  origin when a URL has too little traffic (`--no-fallback` turns that off).
- **wayback-fetch.py:** capture count, first and latest capture with archive
  links, status code mix, how many times the content changed. `--from` and
  `--to` take `YYYYMMDD` dates.
- **parse-sf-export.py:** the screaming-frog-reader checks (status codes,
  redirect chains and loops, canonicals, noindex, titles, descriptions, H1s,
  thin content, page size, response time, orphans, URL hygiene, image alt
  text), merged across tabs by Address. It lists the checks the export could
  not support.
- **gsc-export-parser.py:** per table, exact totals, top rows, position
  buckets, CTR by position band, striking-distance rows (positions 4 to 20),
  gainers and losers for compare exports, and the daily trend from
  `Dates.csv`.
- **ga4-export-parser.py:** per table, exact totals for additive metrics
  (sessions, views, key events, revenue and the like), top rows, and period
  changes when the export has a date comparison. Users, rates and averages
  are never summed, because they don't add up across rows.

## Not built yet

The Search Console API script (live data instead of exports) and the optional
self-hosted service are later phases in `docs/token-reduction-plan.md`.
