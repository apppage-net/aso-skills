---
name: review-insights
description: >-
  Analyse an app's Google Play or App Store reviews with live data: themes with counts, bugs
  tied to app versions, feature requests, what users love (words to reuse in the listing), and
  draft replies to selected reviews. Use when the user asks "what do users say about my app",
  "analyse my reviews", "review sentiment", "top complaints", "feature requests from reviews",
  "reply to reviews", or "why are people giving 1 star". For a rating that is falling, use
  rating-recovery.
metadata:
  version: 1.0.0
---

# Review insights

## Data collection (2-4 calls)

| Call | Why |
|---|---|
| `get_app` | Current version, rating, histogram (iOS) |
| `get_app_reviews` `sort: newest`, limit 30 | What users say about the current versions |
| `get_app_reviews` `stars: 1`, limit 30 | Complaints in depth |
| `get_app_reviews` `stars: 5`, limit 20 (optional) | What users love, in their words |

Use the user's main country; add a second country only if the user's market needs it.
30 reviews per call is a sample, not the whole picture: say the sample size.

## Analysis

1. **Tag each review** with one or two themes: bug/crash, performance, ads, pricing/paywall, missing feature, UX/confusing, login/account, sync/data loss, support, praise-feature, praise-general.
2. **Count** per theme; for bugs, group by app version (the reviews carry it). A theme concentrated in the newest version is a regression.
3. **Quote** one short example per theme (under 20 words, no reviewer names).
4. **Love words**: phrases from 5-star reviews that describe the app's value. These are candidates for the listing and screenshots captions.
5. **Replies (Google Play)**: note how many shown reviews have a developer reply.

## Output

```markdown
# Reviews: <App> — <store>, <country>, <date>
Sample: <n> newest + <n> 1-star (+ <n> 5-star). Rating <r> (<count>).

| Theme | Count | Versions | Example |
|---|---|---|---|
| Sync loses data | 9 | 4.2.0 (7), 4.1.3 (2) | "lost a week of entries after update" |

## Act on
1. <bug or issue> — evidence — owner (dev / product / listing)
## Feature requests
## Words users love (for the listing)
```

## Drafting replies

When asked, draft replies for chosen reviews:

- Under 350 characters on Google Play (the store limit); short on the App Store too.
- Thank, name the specific issue, say what was done or what to do (version, setting, support email from app-context), invite them back. No copy-paste sameness, no promises the user did not approve, no arguing.
- The user posts replies themselves in Play Console or App Store Connect. Never claim a reply was posted.

## Related

`rating-recovery` when 1-star share is rising, `metadata-optimization` to reuse love words, `release-notes` to tell users a fix shipped.
