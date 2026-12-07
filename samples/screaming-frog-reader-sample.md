# Screaming Frog Reader — Sample

## Input
Pasted CSV (Internal All tab excerpt):

```csv
Address,Status Code,Status,Indexability,Title 1,Title 1 Length,Meta Description 1,Meta Description 1 Length,H1-1,Word Count
https://freshtrail.example.com/,200,OK,Indexable,FreshTrail Outdoors - Gear for Every Adventure,47,Shop hiking boots and camping gear at FreshTrail.,49,Welcome to FreshTrail,342
https://freshtrail.example.com/hiking-boots,200,OK,Indexable,,0,,0,Best Hiking Boots 2027,1203
https://freshtrail.example.com/camping-gear,200,OK,Indexable,Camping Gear - FreshTrail Outdoors,35,Camping Gear - FreshTrail Outdoors,35,,890
https://freshtrail.example.com/old-sale,301,Redirect,Non-Indexable,,0,,0,,0
https://freshtrail.example.com/old-sale-2,302,Redirect,Non-Indexable,,0,,0,,0
https://freshtrail.example.com/discontinued-tent,404,Not Found,Non-Indexable,,0,,0,,0
https://freshtrail.example.com/backpacks,200,OK,Indexable,Backpacks for Hiking & Travel | FreshTrail,42,Find the perfect backpack for your next adventure. Lightweight daypacks to heavy-duty expedition packs. Free shipping over $75.,121,Backpacks,2105
```

## Expected output

### Crawl Analysis: freshtrail.example.com

**Source:** Screaming Frog export (pasted CSV)
**URLs analyzed:** 7
**Issues found:** 6 across 4 categories

---

### Critical (0 issues)
No critical issues found.

### High priority (3 issues)

#### Missing title — 1 URL
**Impact:** Pages without titles have no click-worthy snippet in search results.
Google may generate a title, but it's often worse.
**Examples:**
- https://freshtrail.example.com/hiking-boots — no title, 1203 words of content
**Fix:** Add a descriptive title tag. Suggested: "Best Hiking Boots for 2027 | FreshTrail Outdoors" (55 chars)

#### Missing meta description — 1 URL
**Impact:** Google may pull random text from the page. A written description
controls the snippet and improves CTR.
**Examples:**
- https://freshtrail.example.com/hiking-boots — no meta description
**Fix:** Write a meta description targeting the page's primary keyword. Keep under
160 characters.

#### Duplicate title/meta description — 1 URL
**Impact:** Identical title and meta description wastes the description slot.
**Examples:**
- https://freshtrail.example.com/camping-gear — title and meta are identical:
  "Camping Gear - FreshTrail Outdoors"
**Fix:** Write a unique meta description that expands on the title.

### Medium priority (2 issues)

#### 302 temporary redirect should be 301 — 1 URL
**Impact:** 302s don't pass full link equity. If this redirect is permanent, use 301.
**Examples:**
- https://freshtrail.example.com/old-sale-2 → (destination not in export)
**Fix:** Change to 301 if permanent.

#### Missing H1 — 1 URL
**Impact:** H1 reinforces the page topic for search engines and accessibility.
**Examples:**
- https://freshtrail.example.com/camping-gear — no H1 tag
**Fix:** Add an H1 that matches the page's primary topic.

### Low priority (1 issue)

#### 404 page found — 1 URL
**Impact:** Internal links to 404 pages waste crawl budget and create poor UX.
**Examples:**
- https://freshtrail.example.com/discontinued-tent
**Fix:** Remove or redirect internal links pointing to this URL.

---

### Summary
| Priority | Issues | URLs affected |
|---|---|---|
| Critical | 0 | 0 |
| High | 3 | 2 |
| Medium | 2 | 2 |
| Low | 1 | 1 |

### Recommended next steps
1. Add title and meta description to /hiking-boots (high-traffic content page)
2. Write a unique meta description for /camping-gear
3. Change the 302 redirect to 301 if permanent
