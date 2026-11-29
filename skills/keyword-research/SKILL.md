---
name: keyword-research
description: >-
  Find and prioritize App Store and Google Play keywords for an app using live store search
  results: candidate generation from the app, competitors and reviews, competition and demand
  signals read from the actual results, and a primary / long-tail / later list per country.
  Honest about having no search volume. Use when the user asks for "keyword research",
  "keyword ideas", "what keywords should I target", "keywords for my app", or before rewriting
  a title or keyword field.
metadata:
  version: 1.0.0
---

# Keyword research

Read [references/keyword-signals.md](references/keyword-signals.md) before
starting. It defines the signals and the wording; there is no search volume in
this method, and the output must not pretend otherwise.

## Inputs

- The app (id and store), or for a new app: a one-paragraph description and the category.
- Country (default US) and language. Read `aso/app-context.md` if present.
- Seed terms: 3-5 words that describe what the app does. Propose them yourself from the listing if the user has none.

## Process

### 1. Candidates (no calls yet)

Build 25-40 candidates from:

- The listing: title, summary/subtitle, description feature names (`get_app` once if not in context).
- The codebase strings, when in the app's repo ([references/codebase-signals.md](references/codebase-signals.md)).
- Users' words: `get_app_reviews` limit 30 for the app or its top competitor. Feature nouns and problems users write ("sync with google calendar", "no ads").
- Modifiers from keyword-signals.md: audience, format, outcome.

### 2. Read the store for the best 8-12 candidates

One `search_apps` call per candidate (`limit: 30`, the target store and country).
From each result set record: the app's own position (if listed), exact-match
title count, the top 3 apps and their ratings, brand share, relevance of results.
Use `get_app` on a leader only when its rating count or update date decides the
competition level.

Collect competitor vocabulary at the same time: words that appear in 3+ of the
top 10 titles and summaries are candidates too.

### 3. Score and group

Use the Relevance / Competition / Demand hint scheme and the Primary / Long-tail /
Later / Drop groups from keyword-signals.md.

## Output

```markdown
# Keywords: <App> — <store>, <country>, <date>
Method: live store search via AppPage.net; no search volume (see notes).

## Primary
| Keyword | Relevance | Competition | Demand hint | Now | Evidence |
|---|---|---|---|---|---|
| habit tracker | High | High | Strong | #24 | 14/30 exact titles; top 3 have 100k+ ratings |

## Long-tail
...
## Later
...
## Dropped
| Keyword | Why |

## Where to use them
- iOS: title → <kw>, subtitle → <kw>, keyword field → <list> (no repeats)
- Android: title → <kw>, short description → <kw>, description: use <list> naturally
```

Add the Primary and Long-tail terms to the "Target keywords" table in
`aso/app-context.md` with today's positions, so `keyword-rank-check` can track them.

## Budget

A full run is about 10-15 calls. With the anonymous 50/day limit, research one
store and one country per run unless the user has a key.

## Related

`metadata-optimization` to place the keywords, `keyword-rank-check` to track them, `localization` for other countries.
