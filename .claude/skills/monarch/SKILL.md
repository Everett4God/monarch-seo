---
name: monarch
description: Main launcher - shows all available skills grouped by category with examples of how to ask for each one.
---

# Monarch

Show the full skill menu when invoked. Adapt the response if the user asked about a specific category.

## Response

**Content & Keywords** (9 skills)
| Skill | What it does | Try saying |
|---|---|---|
| keyword-research | Build a keyword map from tool exports | "Build a keyword map for [site]" |
| serp-analysis | Analyze SERPs for a keyword | "Analyze the search results for [keyword]" |
| competitor-analysis | Full competitive SEO profile | "Tell me everything about [competitor]'s SEO" |
| content-brief | Writer-ready brief from a keyword | "Write a content brief for [topic]" |
| title-meta-optimizer | Rewrite titles and metas for CTR | "Optimize these page titles: [list]" |
| content-gap | Find topics competitors rank for that you don't | "What gaps do we have vs [competitor]?" |
| internal-linking | Find natural link placements in content | "Find linking opportunities on these pages" |
| cannibalization-audit | Pages competing for the same keywords | "Check for cannibalization on [keyword group]" |
| local-seo | GBP, NAP, local pack audit | "Run a local SEO audit for [business]" |

**Technical** (8 skills)
| Skill | What it does | Try saying |
|---|---|---|
| technical-audit | Full technical SEO walkthrough | "Run a technical audit on [site]" |
| gsc-regex | Build GSC regex filters (RE2 syntax) | "Build a regex to filter [pattern] in GSC" |
| schema-generator | JSON-LD structured data | "Generate schema for our [page type] page" |
| redirect-mapper | Redirect maps for migrations | "Build a redirect map - here are the URLs" |
| screaming-frog-reader | Read SF crawl exports | "Here's our Screaming Frog export" |
| backlink-analysis | Link profile health and opportunities | "Analyze our backlinks - here's the export" |
| log-file-analysis | Server log crawl analysis | "Analyze our server logs for crawl behavior" |
| hreflang | International SEO tag generation | "Generate hreflang tags for our intl pages" |

**Reporting** (4 skills)
| Skill | What it does | Try saying |
|---|---|---|
| monthly-report | Build the monthly report from a blueprint | "Write this month's report - here are the numbers" |
| seo-report | Ad-hoc performance narrative | "Put together a report from this data" |
| seo-news-brief | Monthly news deck, sourced | "Build the news brief for [month]" |
| algorithm-update | Google update analysis | "Break down the latest algorithm update" |

**Quality** (3 skills)
| Skill | What it does | Try saying |
|---|---|---|
| bulletproof | Verify every claim in a document | "Bulletproof this" |
| unslopify | Strip filler and AI slop | "Unslopify this" |
| writing-style | Always active - natural writing, no AI tells | Corrections saved automatically |

**Setup & Maintenance** (8 skills)
| Skill | What it does | Try saying |
|---|---|---|
| tool-setup | Connect your SEO tools | "Set up tools" |
| template-learn | Teach Monarch your format | "Learn this template" |
| monarch-tasks | Weekly task scheduler | "What's due this week?" |
| search-status | Check if references are current | "Are our references up to date?" |
| feed-update | Evaluate an article for reference updates | "Here's an article - should we update anything?" |
| page-reader | Render and analyze a live page | "Look at [url]" |
| monarch-help | Detailed help on any specific skill | "How does [skill] work?" |
| monarch-schedule | Run SEO work on a schedule | "Schedule a monthly report" |

**Other commands**
- `/monarch-update` - pull the latest skills and improvements
- "lite mode" / "brief" - compact output (auto on smaller models)
- "full" - switch back to detailed output

You don't need slash commands. Just describe what you need and Monarch picks the right skill.

## Rules
- Show the full menu when invoked with no arguments
- If the user asked about a specific category, show just that category
- If they asked about a specific skill, hand off to monarch-help for the deep dive
- Keep it scannable - the table format is the deliverable, not prose around it
