# Perplexity AI Search

Last reviewed: 2026-12-02
Sources:
- https://docs.perplexity.ai/guides/perplexitybot
- https://hub-prod.perplexity.ai/hub/technical-faq/how-does-perplexity-follow-robots-txt
- https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md

## Crawlers
Two distinct crawlers:
- **PerplexityBot** — Main crawler for indexing. Respects robots.txt. Blocking it
  prevents full/partial text indexing, but Perplexity may still index domain name,
  headline, and a short summary of blocked pages.
- **Perplexity-User** — User-triggered fetcher, activated when a user queries and
  Perplexity fetches in real time. Third-party reports (Cloudflare) indicate this
  fetcher may not respect robots.txt. Verify against current Perplexity documentation.

## Robots.txt behavior
- PerplexityBot respects robots.txt Disallow directives
- Blocking PerplexityBot prevents full text indexing but NOT domain-level presence
- Perplexity states it does not use crawled content for foundation model pre-training
- Updated agreements require third-party crawlers working with Perplexity to also
  respect robots.txt

## Publisher Program
- Revenue sharing when users reach publisher content through Perplexity
- Originally based on ad revenue tied to citations
- Later added "Comet Plus" pathway with 80% subscription revenue share
- Program includes LA Times, Adweek, and other publishers
- No official optimization guidelines published as part of the program

## Optimization guidance
- **Perplexity has NOT published official optimization guidelines**
- No detailed guidance on how to rank or be cited more frequently
- Third-party guides recommend standard SEO practices, but these are not Perplexity-
  confirmed
- Do not present third-party optimization advice as Perplexity's official position

## Known controversies
- Cloudflare alleged Perplexity used undeclared crawlers to bypass robots.txt (2024)
- Perplexity's current documentation and past practices may differ — treat current
  docs as authoritative over historical reports

## Gaps
- [ ] Full crawler documentation details from docs.perplexity.ai
- [ ] Current state of Perplexity-User robots.txt compliance
- [ ] Publisher Program enrollment details and requirements
