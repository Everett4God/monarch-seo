---
name: monarch-schedule
description: Set up and manage scheduled SEO tasks -- automated reports, rank checks, content audits, and update pulls.
---

# Monarch Schedule

Create, list, and manage scheduled tasks for recurring SEO work.

## Triggers

- "schedule a monthly report"
- "set up automated rank tracking"
- "schedule a weekly content audit"
- "auto-update monarch"
- "set up scheduled tasks"
- "what's scheduled"
- "manage my schedules"

## Process

### When the user wants to create a scheduled task

1. Identify the task type from the list below
2. Confirm the schedule (frequency, day, time) and any parameters
3. Pick where it runs (see "Where a task runs" below). Anything that reads
   or writes client files runs on this computer.
4. Create it:
   - **On this computer:** walk the user through the Claude Code desktop
     app: Code tab > Scheduled > New task, choose "Only on this computer",
     and pick the client folder (`monarch-seo/clients/<name>`) as the
     working folder. Paste the prompt from the template.
   - **In the cloud:** use the Claude Code `/schedule` command or the
     `schedule` skill.
5. Confirm it was created and explain when it will first run

### Where a task runs

| | On this computer (desktop app) | In the cloud (`/schedule`) |
|---|---|---|
| Works from | Your client folder, with your files and exports | A fresh clone of the repo's default branch |
| Sees `clients/` | Yes | No. `clients/` is gitignored, so the clone doesn't have it |
| MCP servers | Your local ones (`claude mcp add`) | claude.ai connectors only |
| Output | Saved in the client folder | Stays in the cloud session |
| Catch | Runs only while the desktop app is open and the computer is awake | Needs GitHub access; on Team or Enterprise plans an admin may need to allow remote sessions |

Default to **on this computer** for every client task. Use the cloud only
for work that needs no client files, such as a general news brief. For a
repeat that only needs to run while the user is working, `/loop` repeats a
prompt inside the current session.

### When the user wants to list or manage tasks

1. List local tasks from the Scheduled page in the desktop app's Code tab,
   and cloud tasks with `/schedule` or the `schedule` skill
2. Show each task's name, schedule, and status
3. Offer to update, pause, or delete any task

## Common scheduled tasks

### Monthly report
- **What:** Generate a monthly SEO performance report for the current client
- **Default schedule:** 1st of every month at 9am
- **Prompt:** "Run the monthly-report skill for this client. Pull the latest
  data from connected sources, generate the report, and save it to
  data/reports/. If connectors are unavailable, note which data is missing."
- **Notes:** Works best with GSC and GA4 connected. Without them, the report
  flags missing sections.

### Weekly rank check
- **What:** Pull current rankings and flag significant changes
- **Default schedule:** Every Monday at 8am
- **Prompt:** "Check current rankings via GSC or the connected rank tracking
  tool. Compare to last week. Flag any keyword that moved more than 3
  positions in either direction. Save the summary to data/rank-checks/."
- **Notes:** Requires GSC or a rank tracking connector.

### Content audit
- **What:** Crawl the site and check for technical/content issues
- **Default schedule:** 1st and 15th of every month
- **Prompt:** "Run a technical-audit on the client's site. Focus on new
  pages since the last audit, broken links, and any indexing issues.
  Save findings to data/audits/."

### Competitor check
- **What:** Monitor competitor rankings and new content
- **Default schedule:** Every Monday at 8am
- **Prompt:** "Check the competitors listed in client-info.md. Flag new
  pages ranking for our target keywords, significant rank changes, and
  any new content themes. Save to data/competitor-checks/."

### Monarch auto-update
- **What:** Pull the latest Monarch skills from the repo
- **Default schedule:** Every Sunday at midnight
- **Prompt:** "Run git pull in the monarch-seo repo root. Report what
  changed. If SETUP-projects.md was updated, note that Projects users
  should re-paste it."
- **Notes:** This updates all client projects at once since they live
  inside the repo tree. Run it on this computer with the monarch-seo folder
  as the working folder: a cloud task would only update its own clone.

### News brief
- **What:** Generate a weekly SEO news digest
- **Default schedule:** Every Friday at 3pm
- **Prompt:** "Run the seo-news-brief skill. Cover the past week's
  algorithm updates, Google announcements, and industry news. Save
  to data/news/."

## Custom tasks

For any task not listed above:

1. Ask the user what should happen and how often
2. Write a clear prompt that a fresh Claude session can execute without
   context from this conversation
3. Include the data source, the output location, and what to do if a
   connector is missing
4. Create the scheduled task

## Rules

- Always confirm the schedule and prompt with the user before creating
- Use clear task names: "monarch-[client]-[task]" (e.g., "monarch-acme-monthly-report")
- Scheduled prompts must be self-contained -- the scheduled session has no
  memory of this conversation
- Include the client directory path in the prompt so the scheduled session
  knows where to work
- Default to conservative schedules -- weekly or monthly, not daily, unless
  the user asks for more frequent
- When listing tasks, group by client
