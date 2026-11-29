---
name: metadata-optimization
description: >-
  Write or rewrite App Store and Google Play listing text: iOS name, subtitle, keyword field,
  promotional text and description; Google Play title, short and full description. Every field
  checked against the store's character limits and metadata rules by a script, with keyword
  placement and before/after comparison. Use when the user asks to "write my title", "optimize
  my subtitle", "fill my keyword field", "rewrite my description", "short description",
  "character limits", or to apply keyword research to the listing.
metadata:
  version: 1.0.0
---

# Metadata optimization

Rules for every field are in [references/store-rules.md](references/store-rules.md).
Read them before writing. Every proposal goes through
`python3 scripts/check_metadata.py` and is shown with its character count.

## Inputs

- The current listing: `get_app` (title, short description/summary, description). If the repo has `fastlane/metadata/`, that is the source of truth (see [references/codebase-signals.md](references/codebase-signals.md)).
- iOS subtitle and keyword field: from the user or fastlane; stores do not publish them.
- Target keywords: from `aso/app-context.md` or a keyword-research run. Without them, run keyword-research first, or at minimum check the 3 intended main keywords with `search_apps` so placement rests on evidence.
- Provable claims from app-context. Nothing else may be claimed.

## iOS: placing keywords

1. **Name (30):** brand + the main keyword: `Habitly: Habit Tracker`. Keep the brand first unless the brand is unknown and the keyword is the product.
2. **Subtitle (30):** second keyword + benefit: `Build routines & daily goals`. No word from the name.
3. **Keyword field (100):** remaining single words, comma-separated, no spaces, no word from name or subtitle, one form per word, no "app"/"free", no competitor brands. Fill to 95-100.
4. **Promotional text (170):** current offer, event or newest feature; changes without review.
5. **Description (4,000):** not indexed. First 3 lines (what shows before "more") state what it does and for whom. Then features as short paragraphs, proof, a closing line. No keyword lists.

## Google Play: placing keywords

1. **Title (30):** brand + main keyword. No "best", "free", "#1", emoji, ALL CAPS.
2. **Short description (80):** a benefit sentence containing the second and third keyword.
3. **Full description (4,000):** indexed. First 167 characters show before "more"; lead with the main keyword. Use each primary keyword 3-5 times across natural sentences and headings, long-tail terms once or twice. Short paragraphs and bullets read well; never a keyword list.

## Process

1. Show the current fields with counts (run the script on them: it also reveals existing problems).
2. Write the proposal. Offer 2-3 variants for the title/name only.
3. Run the script on each variant; fix every error and reconsider each warning.
4. Show a before/after table and say which keyword each field now carries and why (evidence: rank, competition).

```markdown
| Field | Now (chars) | Proposed (chars) | Carries |
|---|---|---|---|
| Name | Habitly (7) | Habitly: Habit Tracker (22) | "habit tracker" — #24 now, 14/30 exact titles |
```

5. If in the app's repo and fastlane metadata exists, offer to write the files.

## What not to do

- Do not stuff. Readability decides conversion, and conversion feeds ranking.
- Do not change the brand name without the user asking.
- Do not change a title that already ranks top 5 for its main keyword without saying the risk.
- Do not write store text in the conversation's language when the storefront's language differs.

## After publishing

Changes to iOS name, subtitle and keywords need a new app version. Suggest
`keyword-rank-check` 7 and 14 days after the change goes live, on the same keywords.
