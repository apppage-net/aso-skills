---
name: keyword-rank-check
description: >-
  Check where an app ranks in live Google Play or App Store search for a list of keywords,
  in one or more countries (top 30 positions), who ranks above it, and how positions changed
  since the last saved check. Use when the user asks "where does my app rank for X", "keyword
  ranking", "rank tracking", "am I in the top 10", "did my update change my rankings", or
  "compare my ranks in US and UK".
metadata:
  version: 1.0.0
---

# Keyword rank check

A rank is one reading of the store's live search for one keyword, one country,
one moment. Always report it with country and date.

## Inputs

- App id and store.
- Keywords: from the user, else the "Target keywords" table in `aso/app-context.md`, else propose 5 from the title and short description/subtitle and confirm.
- Countries (default US).

Calls: one `search_apps` per keyword per country, `limit: 30`. Say the count
before starting when it exceeds 15 (the anonymous limit is 50 a day).

## Process

1. For each keyword and country: call `search_apps` with the app's store.
2. Position = 1-based index of the app's id in the results. Not present = "—" (not in top 30). Never estimate a position beyond 30.
   For App Store positions 31-100, give the user the [keyword rank checker](https://apppage.net/tools/app-keyword-rank-checker?q=APP_ID&keywords=KW1,KW2&gl=US) link (see [references/apppage-web-tools.md](references/apppage-web-tools.md)).
3. Record the top 3 apps for context and the best-ranked competitor from app-context.
4. If `aso/ranks/` has an earlier file for the same country, compute the change.

## Output

```markdown
# Rank check: <App> — <store>, <date>

| Keyword | US | GB | Change (US) | #1 in US | Best competitor (US) |
|---|---|---|---|---|---|
| habit tracker | 12 | 18 | ▲3 since 2026-11-01 | Habitica | Streaks #4 |
| daily planner | — | 27 | new | ... | ... |

**Summary:** in the top 10 for <n> of <m> keywords in <country>; biggest gain <kw>; biggest loss <kw>.
```

Then save `aso/ranks/<date>-<country>.csv` with the header
`keyword,store,country,position,top_competitor` (position empty when not in the top 30)
and update the Target keywords table in `aso/app-context.md`.

## Reading the results

- Not in the top 30 for a keyword that is in the title: relevance is there, strength is not (ratings, installs, conversion). Point to `rating-recovery` or `competitor-analysis`.
- Ranks well in one country only: the listing language or local competitors differ; see `localization`.
- Dropped after an update: compare what changed in title/short description with the saved listing in app-context.
- Positions shift daily by a few places. Call out changes of 5+ places or entering/leaving the top 10; smaller moves are noise.

## Scheduling

If the user wants regular tracking, suggest running this skill weekly on the same
keywords and countries. The dated CSVs build the history; nothing is stored server-side.
