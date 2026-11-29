# Keyword signals without search volume

No public source gives true search volume. Paid tools estimate it from their own
panels. These skills work from what the store itself shows, read live with
`search_apps`, and say so. Never print a made-up volume, difficulty or
"popularity 0-100".

## Signals from one `search_apps` call (limit 30)

| Signal | How to read it | What it suggests |
|---|---|---|
| **Your position** | Index of the app in the results (1-based), or "not in top 30" | Current visibility for the term |
| **Exact-match titles** | Results whose title contains the whole term | High count: the term is contested and established |
| **Leader strength** | Rating counts of the top 5 (one `get_app` each, only when needed) or install bands (Google Play) | Six- and seven-figure rating counts at the top mean a hard term |
| **Relevance of results** | Do the top 10 apps do what the term says? | Off-topic results mean the store has little to match: an opening, or a term nobody searches |
| **Freshness** | Update dates of the top apps (from `get_app` or `find_alternatives`) | Leaders not updated in a year are beatable |
| **Brand share** | How many top results are one big brand's apps | A term owned by a brand is usually not worth chasing |
| **Rating quality** | Ratings under 4.0 among the leaders | Users are not well served: a product and ASO opening |

## Scoring a candidate

Rate each candidate on three things, each Low / Medium / High, and say why in a few words:

1. **Relevance**: would someone searching this be happy to find this app? Low relevance is a stop, whatever else it scores.
2. **Competition**: from the signals above.
3. **Demand hint**: evidence that people search it. Strong: many exact-match titles from established apps, the term appears in leaders' titles. Weak: results are off-topic or tiny apps only. Unknown is a valid answer.

Priority:

- **Primary**: High relevance, demand hint Medium or better, competition the app can realistically meet.
- **Long-tail**: High relevance, Low competition, weaker demand. Best for new apps; several of these add up.
- **Later**: High relevance but High competition; target after ratings grow.
- **Drop**: Low relevance, or a term owned by a brand.

## Generating candidates

- The user's own words for the problem, not only the solution ("can't sleep" as well as "sleep tracker").
- Words in the titles and short descriptions/summaries of the top 10 results for the seed terms. Count how many leaders use each word.
- Feature names from the app's own description, its codebase strings (see [codebase-signals.md](codebase-signals.md)) and its reviews (users' words for features).
- Modifiers: audience ("for kids", "for students"), format ("offline", "widget"), outcome ("fast", "simple"), platform ("for iPad").
- Local language terms per country; never assume a translation is what people search.

## Honest wording

Write "competition: high (the top 5 all have over 1M ratings)" and
"demand hint: strong (12 of the top 30 titles contain the term)". Do not write
"volume: 65" or "difficulty: 72".

The store's search results also change by country, device and user. A rank check
is one reading at one moment: give the date and country with every number.
