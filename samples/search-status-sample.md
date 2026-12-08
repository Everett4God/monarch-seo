# Search Status - Sample

## Input
Monarch-tasks Monday review found a Search Engine Land article claiming "Google
has deprecated the Speakable structured data type."

## Expected behavior

### 1. Classify
Tier 3 (industry reporting) - Search Engine Land is not an official Google source.

### 2. Trace to primary source
Search Google Search Central blog and structured data docs for Speakable changes.

### 3. Result
No confirmation found on Google Search Central or the structured data gallery.
Speakable is still listed as active in the Search gallery.

### 4. Report to operator

```
## Unverified Tier 3 claim: Speakable deprecation

**Source:** Search Engine Land, 2026-12-01
**Claim:** "Google has deprecated the Speakable structured data type"
**Verification result:** NOT CONFIRMED

Checked:
- Google Search Central blog - no announcement
- Structured data gallery - Speakable still listed as supported
- Schema registry - status is Active (US English only)

**Recommendation:** No reference file update. Mark as unverified Tier 3. If
the article cited a specific Google source, provide the link and I'll check
it directly.
```

No reference files are modified. The claim stays in the weekly review log as
"unverified Tier 3."
