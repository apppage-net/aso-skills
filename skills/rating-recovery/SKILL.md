---
name: rating-recovery
description: >-
  Diagnose and fix a low or falling app rating on Google Play or the App Store: find what
  drives 1-star reviews (by version and theme), compare with competitors, and plan the fix,
  the in-app rating prompt (SKStoreReviewController / Play In-App Review API) and review
  replies. Use when the user says "my rating dropped", "low rating", "too many 1-star reviews",
  "how do I get more ratings", "when should I ask for a review", or "rating prompt".
metadata:
  version: 1.0.0
---

# Rating recovery

## Data (3-5 calls)

| Call | Read |
|---|---|
| `get_app` | Rating, rating count, histogram (iOS), current version, update date |
| `get_app_reviews` `stars: 1`, limit 30 | Causes |
| `get_app_reviews` `sort: newest`, limit 30 | Is it getting better or worse on the current version? |
| `find_alternatives` limit 6 | Competitors' ratings: is the problem the app or the category? |

## Diagnose

1. **Share of 1-star**: from the iOS histogram, or the share of 1-2 star in the newest sample (Android). Say the sample size.
2. **Version link**: group 1-star reviews by version. One version with most of them = regression: fix and ship first; nothing else helps until then.
3. **Theme mix** (same tags as review-insights). Common patterns:
   - Crashes or login after an update: engineering fix, then release notes that say it is fixed.
   - Paywall surprise: users expected free. Fix the listing and screenshots to show pricing honestly; adjust paywall timing.
   - Ads: frequency or placement; offer a paid remove-ads option.
   - Data loss / sync: highest damage; reply to every such review with a support path.
4. **Category baseline**: if competitors sit at a similar rating, the gap is smaller than it looks.

## Rating prompt plan

- Ask after a success moment (finished a task, a streak, a saved result), never at launch, never after an error, never in the middle of a flow.
- iOS: `SKStoreReviewController.requestReview` / `requestReview` in SwiftUI; the system shows it at most 3 times in 365 days per user and may show nothing. Do not put a custom "rate us 5 stars" gate before it (against App Store guidelines).
- Android: Play In-App Review API; quota is controlled by Google; no gating or incentives (against Play policy).
- Do not ask users who reported a problem in-app recently; route them to support instead.
- In the app's repo, find the current prompt call and its trigger and propose a concrete change.

## Recovery timeline

1. Fix the top cause and ship (release notes name the fix).
2. Reply to recent 1-star reviews about that cause: say it is fixed in version X. On Google Play many users update their review after a reply.
3. Turn on or move the rating prompt to success moments.
4. Re-check in 14 and 30 days: run this skill again and compare the 1-star share and newest-sample average.

iOS lets developers reset the rating summary with a new version; it removes good
ratings too. Only suggest it when the old rating comes from a version that no longer exists and the new version is clearly better.

## Output

A short diagnosis (cause, evidence, version), the 4-step plan with owners, reply
drafts for the 3-5 most visible 1-star reviews, and the re-check date.
