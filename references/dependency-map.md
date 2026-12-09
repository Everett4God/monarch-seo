# Dependency Map - References → Skills

This file maps which reference files feed which skills. When search-status updates a
reference file, it reads this map to identify which skills are affected by the change
and flags them.

## How to use
- When a reference file is updated, check this map for affected skills
- Flag each affected skill to the operator: "[skill] uses [reference] which was just
  updated - the skill's output may differ from previous runs"
- When adding a new skill, add its dependencies here
- When adding a new reference file, add it here with its consumers

## Map

### references/google/search-essentials.md
- serp-analysis
- content-brief
- technical-audit
- bulletproof (SEO-specific verification)

### references/google/technical-seo.md
- technical-audit
- redirect-mapper
- monthly-report (CWV reporting)

### references/google/content-quality.md
- content-brief
- content-gap
- bulletproof (content quality claims)

### references/google/on-page.md
- title-meta-optimizer
- content-brief
- internal-linking

### references/google/structured-data.md
- schema-generator

### references/google/schema-registry.md
- schema-generator
- serp-analysis (SERP feature eligibility)
- technical-audit (schema audit)
- content-brief (schema recommendations)

### references/google/serp-features.md
- serp-analysis
- monthly-report (SERP feature impact)
- seo-news-brief (AI Overviews coverage)

### references/google/search-console.md
- gsc-regex
- monthly-report
- template-learn (report data pipeline)

### references/bing/webmaster-guidelines.md
- serp-analysis (Bing-specific)
- bulletproof (Bing claims)

### references/bing/indexing.md
- technical-audit (Bing-specific)

### references/bing/content.md
- content-brief (Bing-specific)

### references/bing/structured-data.md
- schema-generator (Bing support)

### references/ai-search/google-aio.md
- serp-analysis (AIO impact)
- monthly-report (AIO metrics)
- seo-news-brief
- bulletproof (AIO claims)

### references/ai-search/chatgpt-search.md
- seo-news-brief
- bulletproof (ChatGPT search claims)

### references/ai-search/perplexity.md
- seo-news-brief
- bulletproof (Perplexity claims)

### references/ai-search/bing-copilot.md
- seo-news-brief

### references/cross-platform/technical-fundamentals.md
- technical-audit
- redirect-mapper

### references/cross-platform/content-fundamentals.md
- content-brief
- content-gap
- bulletproof

### references/branding/default-style.md
- monthly-report (report styling)
- seo-news-brief (deck styling)
- seo-report (report styling)
- algorithm-update (report styling)
- template-learn (baseline to compare against learned formats)

### references/evidence-tiers.md
- monarch-tasks (classify weekly findings)
- feed-update (classify article claims)
- algorithm-update (tag every assertion)
- seo-news-brief (source each news item)
- bulletproof (evaluate claim evidence quality)
- search-status (verify against tier-appropriate sources)

### references/tools/*.md
- tool-setup
- template-learn (report data pipeline)
- monthly-report

---

## Reverse map - skills that call other skills

### page-reader (called by)
- schema-generator (audit existing schema on live pages)
- technical-audit (rendering inspection, CWV, mobile layout)
- serp-analysis (view SERP results, analyze competitor pages)
- content-brief (analyze competitor page layouts and structure)
- title-meta-optimizer (see current rendering of titles/descriptions)
- cannibalization-audit (compare page content visually)
- internal-linking (verify link context on live pages)
- content-gap (read competitor pages in Part B)
- competitor-analysis (live page analysis)
- local-seo (local landing page inspection)
- hreflang (verify existing implementation)
- monthly-report (view dashboards, pull visual context)

### search-status (called by)
- monarch-tasks (Monday review verification pipeline)
- feed-update (verify article claims against primary sources)
- All skills (before recency-sensitive operations)

### schema-generator (called by)
- content-brief (schema recommendations)
- local-seo (LocalBusiness schema)
- technical-audit (schema audit section)
- serp-analysis (SERP feature eligibility)

### screaming-frog-reader (called by)
- technical-audit (crawl data for most audit sections)
- cannibalization-audit (titles, H1s, word counts, URL structure, internal links)
- internal-linking (site content inventory, existing internal link data)
- content-gap (existing page matching from crawl data)
- keyword-research (URL inventory for keyword mapping)
- competitor-analysis (site structure from crawl data)
- redirect-mapper (old/new URL cataloging)

### title-meta-optimizer (called by)
- technical-audit (handoff: fix on-page issues found in audit)

### redirect-mapper (called by)
- technical-audit (handoff: build redirect map when cleanup needed)
- cannibalization-audit (handoff: build redirect map for consolidation)

### content-gap (called by)
- content-brief (gap-driven briefs)

### serp-analysis (called by)
- content-brief (SERP research as input)

### cannibalization-audit (called by)
- content-brief (A3 cannibalization risk check)
- keyword-research (flag keyword/URL conflicts)

### keyword-research (feeds into)
- content-brief (keyword targets)
- content-gap (keyword mapping for matching)
- title-meta-optimizer (keyword data per URL)
- internal-linking (keyword → URL for anchor text)
- cannibalization-audit (keyword mapping for overlap detection)

### bulletproof (quality gate for)
- monthly-report (verify claims before delivery)
- seo-report (verify claims before delivery)
- algorithm-update (verify tier classifications)

### unslopify (quality gate for)
- monthly-report (clean narrative before delivery)
- seo-report (clean narrative before delivery)

### writing-style (applied by)
- unslopify (anti-AI enforcement)
- title-meta-optimizer (title/description writing)
- technical-audit (audit narratives)
- All skills producing human-readable text

### template-learn (blueprints consumed by)
- monthly-report
- seo-news-brief
- seo-report
- algorithm-update
- content-brief
- technical-audit
- All skills that produce deliverables (blueprint lookup chain)
