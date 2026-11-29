---
name: app-context
description: >-
  Create or update aso/app-context.md, the one file of facts about the user's app (store ids,
  platforms, markets, audience, features, claims they can prove, competitors, target keywords)
  that every other ASO skill reads first. Fills most of it automatically from the live store
  listing and the codebase, then asks only what those cannot tell. Use when starting ASO work on
  an app, when the user says "set up my app", "app context", "marketing brief", "positioning",
  or when another skill finds no context file.
metadata:
  version: 1.0.0
---

# App context

Goal: one short, true file that saves every later skill from asking the same
questions. Fill it from data first, ask second.

## 1. Find what exists

- Look for `aso/app-context.md` (also `app-marketing-context.md` or `.claude/app-context.md`). If found, read it, show a summary, and ask what changed.
- If the project is the app's repository, read the signals in [references/codebase-signals.md](references/codebase-signals.md): store metadata files, app name, features, permissions and SDKs.

## 2. Pull the listing

Ask for the store link or id if not known. For each store the app is on:

| Call | Fills |
|---|---|
| `get_app` | Name, developer, category, rating and count, installs band, price model (free, IAP, ads), version, update date, languages (iOS), developer website and email |
| `find_alternatives` (limit 6) | Store-defined competitors |
| `get_developer_apps` (only if the developer has other apps) | Portfolio for cross-promotion |

Search the app by its name with `search_apps` once to find the other store's
version if the user did not give it.

## 3. Ask only the gaps

Ask in one message, numbered, and accept "skip":

1. Who is the app for, in one sentence? What problem does it solve?
2. The 3 features users love most (check against reviews later).
3. Claims you can prove: awards, press, user numbers. Only these may appear in store text.
4. Markets that matter (countries) and the language of each.
5. Main goal for the next 90 days: search visibility, conversion, ratings, revenue, or compliance.
6. iOS only: the current subtitle and keyword field (stores do not publish these).

## 4. Write the file

```markdown
# App context: <App name>
Updated: <YYYY-MM-DD>

## Identity
- Google Play: <package> | App Store: <id>
- Developer: <name> | Website: <url> | Support email: <email>
- Category: <category> | Price model: <free/IAP/subscription/ads/paid>
- Current version: <x> (updated <date>)

## Positioning
- For: <audience>
- Problem: <problem>
- Promise: <one sentence>
- Top features: <3 bullets, user words>
- Provable claims: <list, or "none">

## Markets
| Country | Language | Priority |

## Competitors
| App | Store id | Rating (count) | Why it competes |

## Current listing
- Title / name: <text> (<n> chars)
- Subtitle or short description: <text> (<n> chars)
- iOS keyword field: <text or "unknown">

## Target keywords
(Filled by keyword-research. Keyword | country | last position | date)

## Goal for the next 90 days
<goal and how it will be measured>
```

Save it as `aso/app-context.md`. Show the user the parts you inferred (not the
ones they typed) and ask them to correct anything wrong.

## Related

Next usually: `aso-audit` for a baseline, or `keyword-research` if there are no target keywords yet.
