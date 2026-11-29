---
name: competitor-analysis
description: >-
  Compare an app with its real competitors on Google Play or the App Store using live data:
  who they are (store's similar apps plus who wins the app's keywords), title and keyword
  patterns, ratings and rating counts, update cadence, pricing model, what their users complain
  about, and concrete openings for this app. Use when the user asks "who are my competitors",
  "competitor analysis", "what are the top apps doing", "keyword gap", "how do I beat X", or
  "compare my app with X".
metadata:
  version: 1.0.0
---

# Competitor analysis

## Inputs

- The app (id, store), country (default US), `aso/app-context.md` if present.
- Competitors from the user, else found below. Analyse 3-5; more is noise.

## Finding competitors (2-4 calls)

1. `find_alternatives` (limit 10): the store's own view.
2. `search_apps` (limit 30) for the 2 main keywords: who actually wins the searches.
3. Pick 3-5 that appear in both, or rank top 5 for a main keyword. Say why each was chosen.

## Per competitor (1-3 calls each)

| Call | Read |
|---|---|
| `get_app` | Title pattern, short description/summary, first lines of description, rating, count, installs, price model, update date, languages |
| `get_app_reviews` with `stars: 1` or `2`, limit 15 (top 2-3 competitors) | What their users dislike: the opening for this app |

## Analysis

1. **Title patterns:** which keywords appear in competitors' titles and short descriptions; mark those this app lacks (the visible keyword gap).
2. **Strength:** rating, rating count and installs side by side. A large gap in rating count explains rank gaps better than text.
3. **Cadence:** last update and what's new. Stale leaders (no update in 6+ months) can be overtaken.
4. **Model:** free with ads, IAP, subscription, paid. A different model is a positioning angle.
5. **Complaint map:** group competitors' 1-2 star reviews into themes with counts and one short quote each. Themes this app solves are messaging for its listing and screenshots.
6. **Positioning:** one sentence on how each competitor positions itself, and where the free space is.

## Output

```markdown
# Competitors: <App> — <store>, <country>, <date>

| | <App> | <C1> | <C2> | <C3> |
|---|---|---|---|---|
| Title | | | | |
| Rating (count) | | | | |
| Installs | | | | |
| Last update | | | | |
| Model | | | | |
| Rank for "<kw1>" | | | | |

## Keyword gap (visible text)
| Keyword | Used by | In this app's listing? | Current rank |

## What their users complain about
| Theme | Apps | Count | Example (short quote) | Does this app solve it? |

## Openings
1. <specific, evidence-based opening> → skill to act on it
```

Store review quotes short (under 20 words) and without reviewer names.

## Related

`metadata-optimization` for the keyword gap, `screenshot-optimization` for messaging from the complaint map, `keyword-rank-check` to track the battle.
