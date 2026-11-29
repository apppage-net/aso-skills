---
name: category-scan
description: >-
  Scan a Google Play or App Store category with live top charts (top free, top paid, top
  grossing, per country) to size up a market, find niches with weak leaders, spot apps that
  rank on free but not grossing (or the reverse), and judge an app idea before building it.
  Use when the user asks "what's in the top charts", "is this category crowded", "app idea
  validation", "find a niche", "what apps are making money in X", or "market research for my app".
metadata:
  version: 1.0.0
---

# Category scan

## Inputs

- Store, category id (Google Play like `health_and_fitness`, `game_puzzle`; App Store like `health_and_fitness`, `games_puzzle`), countries (default US).
- Optional: an app idea or the user's app, to place it on the map.

## Data (4-10 calls)

| Call | Read |
|---|---|
| `browse_category` `chart: top_free`, limit 30 | Who gets downloads |
| `browse_category` `chart: grossing`, limit 30 | Who makes money |
| `browse_category` `chart: top_paid`, limit 20 (optional) | Willingness to pay upfront |
| `get_app` for 3-5 interesting entries | Rating count, installs, update date, model |
| `search_apps` for the idea's 2-3 keywords (if an idea is given) | Search competition for the niche |

## Read the charts

- **Concentration**: how many of the top 10 belong to big publishers (check developer names). A chart owned by 3 publishers is hard for an indie.
- **Free vs grossing**: in grossing but not free = strong monetization from a loyal base; in free but not grossing = downloads without revenue (ads model or weak paywall).
- **Weak leaders**: chart apps with rating < 4.0, or no update in 6+ months, or few ratings for their position (newer and rising).
- **Sub-niches**: group the top 30 by what they do; a sub-niche with only one or two apps is an opening if search signals show demand.
- **Country difference**: the same chart in 2 countries shows where local apps win.

## Judging an idea

Score Low/Medium/High with evidence: demand hint (search results, chart presence of similar apps), competition (leader strength), monetization (similar apps in grossing), differentiation (what the complaint themes of leaders leave open; run review-insights on one leader if needed). End with a go / narrow it / don't verdict and the reason.

## Output

```markdown
# Category scan: <category> — <store>, <countries>, <date>
## Snapshot
| # | Top free | Top grossing | Note |
## Findings
1. <finding with evidence>
## Openings
## Verdict (if an idea was given)
```

Charts change daily; a single scan is a snapshot. Save it to `aso/market/<date>-<category>.md` to compare later.
