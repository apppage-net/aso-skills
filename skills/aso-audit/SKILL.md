---
name: aso-audit
description: >-
  Full ASO health audit of a Google Play or App Store listing with live store data: a 0-100
  score over only the factors that could be observed, evidence for every finding, and a
  prioritized fix list. Use when the user asks for an "ASO audit", "ASO score", "review my
  listing", "why am I not ranking", "why are downloads low", or "optimize my store page".
  For writing new text use metadata-optimization; for keyword choice use keyword-research.
metadata:
  version: 1.0.0
---

# ASO audit

Two rules govern the audit (see [references/output-contract.md](references/output-contract.md)):
score only what you observed, and cite the evidence for every finding.

## Inputs

- App id (package name or App Store id) and store. If only a name: `search_apps` to find it, and confirm the match.
- Country (default US). Read `aso/app-context.md` if it exists.
- For the user's own iOS app, ask once for the subtitle and keyword field; continue without them if not given.

## Data collection (about 6-9 calls)

| Call | For |
|---|---|
| `get_app` | Title, short description/summary, description, rating, count, histogram (iOS), installs (Android), version, update date, languages, what's new |
| `find_alternatives` (limit 6) | Competitor baseline |
| `get_app` on the top 2 alternatives | Benchmark for rating count, update cadence, title pattern |
| `get_app_reviews` with `sort: newest`, limit 20 | Recent sentiment, version issues |
| `get_app_reviews` with `stars: 1`, limit 15 | Top complaints |
| `search_apps` for 2-3 core keywords (limit 30) | Visibility: is the app in the results, at what position |

Core keywords: from app-context, else the two most specific phrases in the title
and short description/subtitle.

## Factors and weights

Score each assessed factor 0-10. Weights are re-normalized over assessed factors.

| Factor | iOS weight | Android weight | What a 10 looks like |
|---|---|---|---|
| Title | 20 | 20 | Brand plus the main keyword, uses 24-30 characters, readable |
| Subtitle (iOS) / short description (Android) | 15 | 15 | A second keyword plus a clear benefit, near the limit |
| Keyword field (iOS) | 15 | — | 95-100 characters, no repeats of title/subtitle words, no plurals of each other |
| Full description | 5 | 15 | iOS: first three lines sell. Android: main keywords appear naturally 3-5 times, structure, no stuffing |
| Search visibility | 15 | 15 | Top 10 for its core keywords in the target country |
| Ratings | 15 | 15 | 4.5+ with a rating count in line with the top competitors |
| Review health | 5 | 10 | Few recent 1-star reviews, a pattern of developer replies (Android shows replies) |
| Freshness | 5 | 5 | Updated in the last 60 days, what's new says something specific |
| Localization | 5 | 5 | Languages for the markets in app-context |

Visual factors (screenshots, icon, video) are not returned by any tool. List them
as "Not assessed" unless the user shares images; then use the screenshot-optimization skill's checklist. The browser [ASO audit](https://apppage.net/tools/aso-audit?q=APP_ID&gl=US) also checks screenshot count, video and feature graphic; offer the link.

## Report

```markdown
# ASO audit: <App> (<store>, <country>), <date>
Data: live from <store> via AppPage.net.

**Score: <n>/100** over <k> of <m> factors (not assessed: <list>)

| Factor | Score | Evidence |
|---|---|---|
| Title | 6/10 | "Habitly" is 7 of 30 characters; no keyword |
...

## Top fixes (by impact)
1. <fix> — why (evidence) — how (skill or exact text)
...

## Benchmarks
| | This app | <Competitor 1> | <Competitor 2> |
| Rating (count) | | | |
| Last update | | | |
| Title pattern | | | |

## Not assessed
<factor> — what would let it be assessed
```

Check any text you propose in the fix list with `scripts/check_metadata.py`.
Save the report as `aso/audits/<date>.md` when working in a project.

## Related

`metadata-optimization` to write the fixes, `keyword-rank-check` to track the core keywords, `rating-recovery` if ratings scored under 6.
