# Dependency Map — References → Skills

This file maps which reference files feed which skills. When search-status updates a
reference file, it reads this map to identify which skills are affected by the change
and flags them.

## How to use
- When a reference file is updated, check this map for affected skills
- Flag each affected skill to the operator: "[skill] uses [reference] which was just
  updated — the skill's output may differ from previous runs"
- When adding a new skill, add its dependencies here
- When adding a new reference file, add it here with its consumers

## Map

### references/google/search-essentials.md
- content:serp-analysis
- content:content-brief
- technical:technical-audit
- bulletproof (SEO-specific verification)

### references/google/technical-seo.md
- technical:technical-audit
- technical:redirect-mapper
- reporting:monthly-report (CWV reporting)

### references/google/content-quality.md
- content:content-brief
- content:content-gap
- bulletproof (content quality claims)

### references/google/on-page.md
- content:title-meta-optimizer
- content:content-brief
- content:internal-linking

### references/google/structured-data.md
- technical:schema-generator

### references/google/schema-registry.md
- technical:schema-generator
- content:serp-analysis (SERP feature eligibility)
- technical:technical-audit (schema audit)
- content:content-brief (schema recommendations)

### references/google/serp-features.md
- content:serp-analysis
- reporting:monthly-report (SERP feature impact)
- reporting:seo-news-brief (AI Overviews coverage)

### references/google/search-console.md
- technical:gsc-regex
- reporting:monthly-report
- aggregation:template-learn (report data pipeline)

### references/bing/webmaster-guidelines.md
- content:serp-analysis (Bing-specific)
- bulletproof (Bing claims)

### references/bing/indexing.md
- technical:technical-audit (Bing-specific)

### references/bing/content.md
- content:content-brief (Bing-specific)

### references/bing/structured-data.md
- technical:schema-generator (Bing support)

### references/ai-search/google-aio.md
- content:serp-analysis (AIO impact)
- reporting:monthly-report (AIO metrics)
- reporting:seo-news-brief
- bulletproof (AIO claims)

### references/ai-search/chatgpt-search.md
- reporting:seo-news-brief
- bulletproof (ChatGPT search claims)

### references/ai-search/perplexity.md
- reporting:seo-news-brief
- bulletproof (Perplexity claims)

### references/ai-search/bing-copilot.md
- reporting:seo-news-brief

### references/cross-platform/technical-fundamentals.md
- technical:technical-audit
- technical:redirect-mapper

### references/cross-platform/content-fundamentals.md
- content:content-brief
- content:content-gap
- bulletproof

### references/branding/default-style.md
- reporting:monthly-report (report styling)
- reporting:seo-news-brief (deck styling)
- reporting:seo-report (report styling)
- reporting:algorithm-update (report styling)
- aggregation:template-learn (baseline to compare against learned formats)

### references/evidence-tiers.md
- monarch-tasks (classify weekly findings)
- feed-update (classify article claims)
- reporting:algorithm-update (tag every assertion)
- reporting:seo-news-brief (source each news item)
- bulletproof (evaluate claim evidence quality)
- search-status (verify against tier-appropriate sources)

### references/tools/*.md
- aggregation:tool-setup
- aggregation:template-learn (report data pipeline)
- reporting:monthly-report

---

## Reverse map — skills that call other skills

### page-reader (called by)
- technical:schema-generator (audit existing schema on live pages)
- technical:technical-audit (rendering inspection, CWV, mobile layout)
- content:serp-analysis (view SERP results, analyze competitor pages)
- content:content-brief (analyze competitor page layouts and structure)
- content:title-meta-optimizer (see current rendering of titles/descriptions)
- content:cannibalization-audit (compare page content visually)
- content:internal-linking (verify link context on live pages)
- content:content-gap (read competitor pages in Part B)
- content:competitor-analysis (live page analysis)
- content:local-seo (local landing page inspection)
- technical:hreflang (verify existing implementation)
- reporting:monthly-report (view dashboards, pull visual context)

### search-status (called by)
- monarch-tasks (Monday review verification pipeline)
- feed-update (verify article claims against primary sources)
- All skills (before recency-sensitive operations)

### schema-generator (called by)
- content:content-brief (schema recommendations)
- content:local-seo (LocalBusiness schema)
- technical:technical-audit (schema audit section)
- content:serp-analysis (SERP feature eligibility)

### screaming-frog-reader (called by)
- technical:technical-audit (crawl data for most audit sections)
- content:cannibalization-audit (titles, H1s, word counts, URL structure, internal links)
- content:internal-linking (site content inventory, existing internal link data)
- content:content-gap (existing page matching from crawl data)
- content:keyword-research (URL inventory for keyword mapping)
- content:competitor-analysis (site structure from crawl data)
- technical:redirect-mapper (old/new URL cataloging)

### title-meta-optimizer (called by)
- technical:technical-audit (handoff: fix on-page issues found in audit)

### redirect-mapper (called by)
- technical:technical-audit (handoff: build redirect map when cleanup needed)
- content:cannibalization-audit (handoff: build redirect map for consolidation)

### content-gap (called by)
- content:content-brief (gap-driven briefs)

### serp-analysis (called by)
- content:content-brief (SERP research as input)

### cannibalization-audit (called by)
- content:content-brief (A3 cannibalization risk check)
- content:keyword-research (flag keyword/URL conflicts)

### keyword-research (feeds into)
- content:content-brief (keyword targets)
- content:content-gap (keyword mapping for matching)
- content:title-meta-optimizer (keyword data per URL)
- content:internal-linking (keyword → URL for anchor text)
- content:cannibalization-audit (keyword mapping for overlap detection)

### bulletproof (quality gate for)
- reporting:monthly-report (verify claims before delivery)
- reporting:seo-report (verify claims before delivery)
- reporting:algorithm-update (verify tier classifications)

### unslopify (quality gate for)
- reporting:monthly-report (clean narrative before delivery)
- reporting:seo-report (clean narrative before delivery)

### writing-style (applied by)
- unslopify (anti-AI enforcement)
- content:title-meta-optimizer (title/description writing)
- technical:technical-audit (audit narratives)
- All skills producing human-readable text

### template-learn (blueprints consumed by)
- reporting:monthly-report
- reporting:seo-news-brief
- reporting:seo-report
- reporting:algorithm-update
- content:content-brief
- technical:technical-audit
- All skills that produce deliverables (blueprint lookup chain)
