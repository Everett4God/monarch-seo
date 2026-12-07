# Schema Registry — Types, Rich Results, and Search Outcomes

Last reviewed: 2026-12-02
Primary sources:
- Google Search gallery: https://developers.google.com/search/docs/appearance/structured-data/search-gallery
- schema.org: https://schema.org
- Google's per-type documentation (linked per entry)

## How to read this registry

Each entry tracks:
- **Schema type** — The schema.org type(s) used
- **Google rich result** — Whether it currently triggers a rich result in Google Search
- **Other search outcomes** — Maps, Knowledge Graph, AI features, etc.
- **Bing support** — Whether Bing uses this type (when known)
- **Status** — Active / Deprecated rich result / Beta / Valid only
- **Last changed** — When the status last changed, with source
- **Notes** — Caveats, deprecation history, recommendations

## Status definitions
- **Active** — Google currently supports this for rich results. Eligible when markup is
  valid and meets quality requirements.
- **Deprecated rich result** — Google no longer shows the rich result, but the schema
  type remains valid, is still crawled, and may benefit AI features and content
  understanding. Do not remove.
- **Beta** — Google is testing this. May not be available to all sites or in all regions.
- **Valid only** — Valid schema.org type with no current Google rich result. May still
  benefit structured data understanding, AI features, or other platforms.

---

## Google-supported structured data (from Search gallery)

### Article
- **Schema types:** Article, NewsArticle, BlogPosting
- **Google rich result:** Active — Article rich result (headline, image, date, author)
- **Other outcomes:** AIO citation eligibility, Discover feed
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/article

### Breadcrumb
- **Schema type:** BreadcrumbList
- **Google rich result:** Active — Breadcrumb trail in search results
- **Other outcomes:** Improves site hierarchy understanding
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/breadcrumb

### Carousel
- **Schema type:** ItemList
- **Google rich result:** Active — Carousel display for lists (recipes, courses, etc.)
- **Other outcomes:** Enhanced visual display
- **Bing:** Not confirmed
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/carousel

### Course list
- **Schema types:** Course, ItemList
- **Google rich result:** Active — Course listing rich result
- **Other outcomes:** Education-specific display
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/course

### Dataset
- **Schema type:** Dataset
- **Google rich result:** Active — Dataset search result (also in Google Dataset Search)
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/dataset

### Discussion forum
- **Schema types:** DiscussionForumPosting
- **Google rich result:** Active — Forum post display with author, date, reply count
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/discussion-forum

### Education Q&A
- **Schema types:** Quiz
- **Google rich result:** Active — Education-specific Q&A display
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/education-qa

### Employer aggregate rating
- **Schema types:** EmployerAggregateRating
- **Google rich result:** Active — Star rating for employers in job search
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/employer-rating

### Event
- **Schema type:** Event
- **Google rich result:** Active — Event listing with date, location, ticket info
- **Other outcomes:** Google Events experience, Maps event display
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/event

### Image metadata
- **Schema types:** ImageObject (with IPTC/EXIF metadata)
- **Google rich result:** Active — Image license and creator info in Google Images
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/image-license-metadata

### Job posting
- **Schema type:** JobPosting
- **Google rich result:** Active — Job listing in Google for Jobs
- **Other outcomes:** Google for Jobs integration
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/job-posting

### Local business
- **Schema type:** LocalBusiness (and subtypes: Restaurant, Store, etc.)
- **Google rich result:** Active — Business details in Knowledge Panel
- **Other outcomes:** Google Maps, local pack, business hours, reviews
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/local-business
- **Note:** Google Business Profile is the primary driver for local results, but schema
  reinforces and supplements it

### Math solver
- **Schema types:** MathSolver
- **Google rich result:** Active — Math problem display with solver tool
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/math-solver

### Movie
- **Schema type:** Movie
- **Google rich result:** Active — Movie details with ratings, cast, reviews
- **Other outcomes:** Knowledge Panel enrichment
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/movie

### Organization
- **Schema type:** Organization
- **Google rich result:** Active — Organization details in Knowledge Panel
- **Other outcomes:** Knowledge Graph, brand SERP enrichment, logo display
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/organization

### Product
- **Schema types:** Product, Review, AggregateRating, Offer
- **Google rich result:** Active — Product listing with price, availability, reviews
- **Other outcomes:** Google Shopping, Merchant Center enrichment
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/product
- **Note:** Merchant Center listings provide richer product results than schema alone

### Profile page
- **Schema type:** ProfilePage
- **Google rich result:** Active — Profile page display with social links
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/profile-page

### Q&A
- **Schema type:** QAPage
- **Google rich result:** Active — Q&A page display for single-question pages
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/qapage
- **Note:** This is for pages with one question and multiple user-submitted answers
  (like Stack Overflow). Different from FAQ.

### Recipe
- **Schema type:** Recipe
- **Google rich result:** Active — Recipe card with image, rating, cook time, nutrition
- **Other outcomes:** Google Images recipe display, Discover
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/recipe

### Review snippet
- **Schema types:** Review, AggregateRating
- **Google rich result:** Active — Star rating display in search results
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/review-snippet
- **Note:** Self-serving reviews (reviewing your own product on your own site) are not
  eligible

### Software app
- **Schema type:** SoftwareApplication
- **Google rich result:** Active — App info with rating, price
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/software-app

### Speakable
- **Schema type:** SpeakableSpecification
- **Google rich result:** Active — Marks content suitable for text-to-speech by Google
  Assistant and news devices
- **Status:** Active (US English only)
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/speakable

### Subscription and paywalled content
- **Schema type:** CreativeWork (with isAccessibleForFree)
- **Google rich result:** Not a visual rich result — signals which content is behind a
  paywall so Google can index it properly
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/paywalled-content

### Vacation rental
- **Schema type:** VacationRental
- **Google rich result:** Active — Vacation rental listing
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/vacation-rental

### Video
- **Schema type:** VideoObject, Clip, SeekToAction
- **Google rich result:** Active — Video rich result with thumbnail, duration, upload date
- **Other outcomes:** Google Video search, key moments in video
- **Bing:** Supported
- **Status:** Active
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/video

---

## Deprecated rich results (schema still valid)

### FAQ
- **Schema type:** FAQPage
- **Google rich result:** DEPRECATED — Rich result removed May 7, 2026. Previously
  showed expandable Q&A directly in search results.
- **Timeline:** Aug 2023: restricted to authoritative health/government sites. May 2026:
  fully removed for all sites. June 2026: Search Console FAQ report and Rich Results
  Test support removed.
- **Bing:** Still supported as of last check
- **Status:** Deprecated rich result
- **Schema validity:** Fully valid. Google still crawls it, uses it for content
  understanding, and it may benefit AI feature eligibility.
- **Recommendation:** Keep existing FAQ schema. Still recommended for pages with genuine
  Q&A content. Do not remove.
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/faqpage

### HowTo
- **Schema type:** HowTo
- **Google rich result:** DEPRECATED — Rich result removed in September 2023.
- **Bing:** Not confirmed if supported
- **Status:** Deprecated rich result
- **Schema validity:** Fully valid. May benefit content understanding and AI features.
- **Recommendation:** Keep existing HowTo schema for genuine instructional content.
- **Docs:** https://developers.google.com/search/docs/appearance/structured-data/how-to

---

## Common types without Google rich results (still valuable)

### WebSite
- **Schema type:** WebSite
- **Google rich result:** None — but enables sitelinks search box
- **Other outcomes:** Sitelinks search box, site name display
- **Recommendation:** Implement on homepage for site-level signals

### WebPage
- **Schema type:** WebPage
- **Google rich result:** None
- **Other outcomes:** General content understanding
- **Recommendation:** Useful for establishing page-level metadata

### Person
- **Schema type:** Person
- **Google rich result:** None directly — but feeds Knowledge Graph
- **Other outcomes:** Knowledge Graph, author attribution
- **Recommendation:** Use on author/about pages, especially for E-E-A-T signals

### Service
- **Schema type:** Service
- **Google rich result:** None
- **Other outcomes:** Content understanding
- **Recommendation:** Use on service pages for structured description

---

## Maintenance

This registry is updated through the `monarch-tasks` weekly review and `feed-update`
skill. Changes follow the evidence tier system:
- Tier 1 (Google announcement) updates status immediately (with operator approval)
- Tier 3 (industry reporting) flags the entry for verification against primary source
- Always cite the source and date of the status change
- Check the Google Search gallery quarterly for additions or removals
