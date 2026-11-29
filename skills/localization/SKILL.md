---
name: localization
description: >-
  Plan and write App Store and Google Play listing localization: which countries to enter
  first (from live search and chart data per country), local keywords that people actually
  use, culturally adapted title, subtitle/short description and keyword fields, and extra iOS
  keyword space from localizations a storefront also indexes. Use when the user asks to
  "localize my listing", "translate my app store page", "expand to new countries", "which
  markets", "keywords in German", or "international ASO".
metadata:
  version: 1.0.0
---

# Localization

Translation is not localization: the words people search differ by market.
Check every local keyword in the local store before using it.

## 1. Choose markets (if the user has not)

- `get_app`: current languages (iOS) and category.
- For 4-6 candidate countries, `search_apps` for the app's main keyword translated (limit 30, that `country`): Is the app visible already? Are leaders local apps or global ones? Ratings of leaders.
- Optionally `browse_category` for the app's category per country to see local leaders.
- Rank markets by: app already visible (cheap win) > weak local competition > market size and monetization the user cares about.

## 2. Local keywords per market

1. Translate the target keywords, then generate local alternatives: synonyms, the term locals use, English loanwords (many markets search English terms for apps).
2. Check the best 5-8 per market with `search_apps` in that country and read the signals from [references/keyword-signals.md](references/keyword-signals.md).
3. Keep terms with relevant results; drop translations that return off-topic apps.

Native-speaker review is worth recommending for the top market; say where you are unsure.

## 3. Write the localized fields

Same rules as metadata-optimization ([references/store-rules.md](references/store-rules.md)),
checked with `python3 scripts/check_metadata.py`. Some languages run 20-40% longer;
plan the title around the 30-character limit rather than translating the English one.

## iOS: extra keyword space

App Store storefronts index more than one localization. The US storefront, for
example, also indexes Spanish (Mexico) and other localizations Apple lists; many
storefronts index English (UK) or (US). Adding a localization the storefront
indexes gives another name, subtitle and 100-character keyword field. Use it for
real local terms, not for duplicates. Check Apple's current storefront list
before relying on a specific pairing and say the date checked.

## Google Play

Each language has its own title, short and full description. Google Play can
machine-translate missing languages; a hand-written short description for top
markets is worth it. Custom store listings per country can target a country with
different text and graphics.

## Output

```markdown
# Localization plan: <App>, <date>
| Market | Why | Main local keyword | Leader there | App visible now |
## <Market>: <language>
| Field | Text | Chars | Keyword carried |
```

Save per locale to `aso/metadata/<locale>.md` in a project, or as fastlane files if the repo uses fastlane.
