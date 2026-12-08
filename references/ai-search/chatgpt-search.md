# ChatGPT Search (OpenAI)

Last reviewed: 2026-12-02
Source: https://help.openai.com/en/articles/12627856-publishers-and-developers-faq
Note: FAQ URL may have shifted. Content verified from search results and cached versions.
Flag for manual re-verification.

## How ChatGPT Search works
- Any public website can appear in ChatGPT search results
- ChatGPT search uses Bing's index (confirmed by OpenAI, corroborated by third-party
  testing - though some tests suggest Google may also be used in some cases)

## Crawlers
Two separate crawlers with different purposes:
- **OAI-SearchBot** - Used for search/citations. Block via robots.txt to remove from
  ChatGPT search results.
- **GPTBot** - Used for model training data. Block via robots.txt to exclude from
  training. Blocking GPTBot does NOT affect search visibility.
- These are independent - block one or both depending on your preference

## Robots.txt
- Allow OAI-SearchBot to appear in ChatGPT search results
- Pages must be crawlable for the noindex meta tag to be read
- Blocking OAI-SearchBot removes the domain from search citations

## Referral tracking
- ChatGPT automatically adds `utm_source=chatgpt.com` to referral URLs
- Use this to track traffic from ChatGPT in analytics

## Ranking / visibility guidance
- **OpenAI has NOT published detailed ranking or visibility guidelines**
- No official guidance on how to rank higher in ChatGPT search results
- Since it relies on Bing's index, Bing SEO best practices likely apply - but this is
  inference, not confirmed by OpenAI
- Do not present this inference as fact in deliverables

## Gaps
- [ ] Confirm current FAQ URL (may have been reorganized)
- [ ] Any updated guidance from OpenAI on publisher visibility
- [ ] Whether Bing index reliance is still the sole mechanism
