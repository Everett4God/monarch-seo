# Schema Generator - Sample

## Input
> "Generate schema for our coffee roasting class events page. We run monthly
> classes in Portland, OR."

## Expected output

### Schema: Event for Brewcraft Coffee Co. roasting class

**Status:** Active rich result
**Rich result type:** Event listing with date, location, ticket info
**Other benefits:** Google Events experience, Maps event display
**Platform:** Google + Bing (both supported)

### JSON-LD

```json
{
  "@context": "https://schema.org",
  "@type": "Event",
  "name": "Coffee Roasting Masterclass",
  "description": "Learn the art of coffee roasting in a hands-on workshop.",
  "startDate": "2027-01-15T10:00:00-08:00",
  "endDate": "2027-01-15T13:00:00-08:00",
  "eventStatus": "https://schema.org/EventScheduled",
  "eventAttendanceMode": "https://schema.org/OfflineEventAttendanceMode",
  "location": {
    "@type": "Place",
    "name": "Brewcraft Coffee Co.",
    "address": {
      "@type": "PostalAddress",
      "streetAddress": "123 Roast Lane",
      "addressLocality": "Portland",
      "addressRegion": "OR",
      "postalCode": "97201",
      "addressCountry": "US"
    }
  },
  "organizer": {
    "@type": "Organization",
    "name": "Brewcraft Coffee Co.",
    "url": "https://brewcraft.example.com"
  },
  "offers": {
    "@type": "Offer",
    "url": "https://brewcraft.example.com/classes/roasting",
    "price": "75.00",
    "priceCurrency": "USD",
    "availability": "https://schema.org/InStock",
    "validFrom": "2026-12-01"
  },
  "image": "https://brewcraft.example.com/images/roasting-class.jpg"
}
```

### Field status
| Field | Status | Notes |
|---|---|---|
| name | Required | Event name |
| startDate | Required | ISO 8601 format with timezone |
| location | Required | Physical location for in-person events |
| eventStatus | Recommended | Scheduled/Cancelled/Postponed |
| offers | Recommended | Adds price and availability to rich result |
| image | Recommended | Improves rich result appearance |
| description | Recommended | Shown in some event displays |

### Expected outcome
This markup makes the page eligible for Google's event rich result and the Google
Events experience. Events may also appear in Maps for local searches. Eligibility
does not guarantee display - Google decides whether to show the rich result.

### Testing
- Rich Results Test: https://search.google.com/test/rich-results
- Schema Markup Validator: https://validator.schema.org/
