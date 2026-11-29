# Output rules shared by every skill

## Evidence

1. **Only what was observed gets a number.** A factor without data is "Not assessed" and carries no score and no weight.
2. **Every finding cites its evidence**: a rank with country and date, a character count, a rating and rating count, a review quote, a field value. Advice that would fit any app does not belong in the output.
3. **Say where data came from**: "live from Google Play via AppPage.net, 2026-11-29, US" once per report, and the date with any rank.
4. **Separate facts from suggestions.** Facts first, then recommendations, each tied to a fact.

## Writing proposals

- Give finished text the user can paste, with the character count next to each field, checked by `scripts/check_metadata.py`.
- Offer two or three variants only where the choice is real (a title), not for every field.
- No invented claims: user counts, awards, "#1", press quotes or features the app does not have. Ask when unsure.
- Match the language of the target storefront. Write store text in the user's market language even when the conversation is in another.

## Saving results (only when the user wants files, or when working in the app's repo)

Use an `aso/` folder in the project root unless the project already has one:

| File | Content |
|---|---|
| `aso/app-context.md` | The app context from the app-context skill |
| `aso/ranks/<YYYY-MM-DD>-<country>.csv` | `keyword,store,country,position,top_competitor` |
| `aso/audits/<YYYY-MM-DD>.md` | Audit reports |
| `aso/metadata/<locale>.md` | Proposed listing text per locale |

Dated files let the next run compare with this one. Never save API keys, review
authors' names or other personal data.

## Ending a report

End with at most five next actions, ordered by expected impact, each with the
skill that does it (for example "Run keyword-rank-check again in 14 days").
