---
name: developer-portfolio
description: >-
  Review all apps of one developer or publisher on Google Play or the App Store with live
  data: ratings, installs, update cadence, categories, listing consistency, apps to fix,
  invest in or retire, and cross-promotion between them. Also works on a competitor
  publisher to see their strategy. Use when the user asks "review all my apps", "my developer
  account", "which of my apps should I focus on", "cross-promote my apps", or "what else does
  this developer publish".
metadata:
  version: 1.0.0
---

# Developer portfolio

## Data (2-6 calls)

| Call | Read |
|---|---|
| `get_developer_apps` (`developer` name on Google Play; `developer_id` on the App Store), limit 60 | All apps with rating and basic data |
| `get_app` for the 3-5 most important apps | Installs, rating count, update date, monetization, website and privacy policy |
| `get_app_privacy` for 1-2 apps (optional) | Policy URL present, declarations consistent across apps |

Find the developer name or id from any one app with `get_app` first.

## Analysis

1. **Table** of all apps: title, category, rating (count), installs (Android), last update.
2. **Segments:**
   - **Stars**: good rating and the most installs or ratings; protect and grow (ASO, localization).
   - **Fixable**: decent installs, rating under 4.0 or no update in 6+ months; run `rating-recovery` / `aso-audit`.
   - **Long tail**: few installs, little traffic; cheap ASO wins or candidates to merge or retire.
   - **Risk**: no update in 12+ months (target API level / store removal risk on Google Play), missing privacy policy, inconsistent developer website.
3. **Consistency**: same developer website and support email across apps (one app-ads.txt serves all apps listing the same website), consistent brand and icon style.
4. **Cross-promotion**: pairs with overlapping audiences (same category or complementary use). Suggest where to promote inside apps and the developer page on each store.

## Output

```markdown
# Portfolio: <developer> — <store>, <date>
| App | Category | Rating (count) | Installs | Last update | Segment |
## Focus next
1. <app> — <why> — <skill>
## Risks
## Cross-promotion ideas
```
