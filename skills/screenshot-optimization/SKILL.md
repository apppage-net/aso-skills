---
name: screenshot-optimization
description: >-
  Plan App Store and Google Play screenshots, captions, icon and preview video: a slot-by-slot
  storyboard with caption copy, built from what competitors say, what users love and complain
  about in reviews, and the store's size and count rules. Reviews the user's current images
  when they share them. Use when the user asks about "screenshots", "screenshot captions",
  "store creatives", "app icon", "preview video", "feature graphic", or "my page doesn't convert".
metadata:
  version: 1.0.0
---

# Screenshot optimization

Search ranking brings visitors; screenshots decide whether they install. No tool
returns image content, so this skill works from text evidence and from images
the user shares.

## Inputs

- The app (`get_app`), `aso/app-context.md`.
- What users love and hate: the "Words users love" and theme table from review-insights, or `get_app_reviews` (`stars: 5` limit 20, `stars: 1` limit 20).
- Competitors' positioning: `get_app` on the top 3 from `find_alternatives` (titles, first description lines).
- The current screenshots: ask the user to share the images or their files from the repo (`fastlane/screenshots/`, design exports). If they cannot, mark the current set "Not assessed" and plan from scratch.

## Store facts

| | App Store | Google Play |
|---|---|---|
| Count | Up to 10 per device size | 2-8 phone screenshots per listing (more device types allowed) |
| Seen in search | First 3 (portrait) or first 1 (landscape) | Search shows few or none on most layouts; the listing shows the first 3-4 |
| Video | Up to 3 App Previews, 15-30 s, autoplays muted | 1 YouTube video, shown before screenshots |
| Other | Custom Product Pages for ad audiences | Feature graphic 1024×500; custom store listings |

## The storyboard

1. **Slot 1: the promise.** The main benefit in 2-5 words, and the screen that proves it. This is the screenshot that must win the search result.
2. **Slot 2-3: the top two features** users love (use their words from 5-star reviews).
3. **Slot 4: the answer to the top competitor complaint** this app solves ("No ads, ever", "Works offline").
4. **Slot 5: proof** — only claims from app-context (rating, award, users).
5. **Slots 6+:** secondary features, integrations, personalization, pricing clarity if paywall surprises appear in 1-star reviews.

Caption rules: one idea per screenshot, 2-6 words headline, readable at thumbnail size, benefit before feature, same visual system across slots, localized per market. Main keyword in the first captions when it reads naturally.

## Review of current images (when shared)

Score each 0-10 with a reason: first-three message clarity, caption legibility at small size, benefit vs feature, consistency, proof, matches the listing promise, localized. Then list the top 3 changes.

## Icon

Simple shape readable at 60 px, one focal object, no text or tiny details, contrast against both light and dark store backgrounds, distinct from the top 5 competitors' icons (ask the user for theirs or describe them from the store page). Test with Product Page Optimization (iOS) or store listing experiments (Google Play).

## Output

```markdown
# Screenshot plan: <App>, <store>, <date>
| Slot | Headline (caption) | Sub-line | Screen to show | Evidence |
|---|---|---|---|---|
| 1 | Build habits that stick | 4.8★ from 20k people | Streak view | "finally a tracker I keep using" (5★ theme ×11) |
## Video (optional): beat-by-beat, 0-3 s hook first
## Test plan: what to A/B first and how long
```
