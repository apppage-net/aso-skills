---
name: aso
description: >-
  Entry point for App Store Optimization and app launch work on Google Play and the App Store.
  Use first when the user asks about their app's store listing, ranking, keywords, title,
  subtitle, description, screenshots, reviews, ratings, competitors, top charts, localization,
  release notes, data safety, privacy labels, privacy policy, account deletion page, app-ads.txt
  or launching an app, and the right specialist skill is not obvious. Triggers: "/aso", "ASO",
  "help me with my app", "why isn't my app ranking", "get more downloads", "which skill should I use".
  Skip when the user already named a specific skill.
metadata:
  version: 1.0.0
---

# ASO router

Pick the one specialist skill (at most three, in order) that fits the request, say
which in one line (`→ keyword-rank-check`), then read that skill's `SKILL.md` and
follow it. Do not answer the ASO question from general knowledge here.

## First: is the data connection there?

These skills read live store data from the AppPage.net MCP server (tools named
`search_apps`, `get_app`, `get_app_reviews`...). If those tools are not
available, tell the user once how to connect (see
[references/apppage-mcp.md](references/apppage-mcp.md)) and continue in
paste mode: ask for the listing text and work from that.

## Routing table

| The user wants to... | Skill |
|---|---|
| Set up the app's facts once so every skill uses them | `app-context` |
| Know what is wrong with the listing, get a score, "why am I not ranking" | `aso-audit` |
| Find keywords to target | `keyword-research` |
| Know where the app ranks for keywords, in which countries | `keyword-rank-check` |
| Write or rewrite title, subtitle, keyword field, short or full description | `metadata-optimization` |
| Compare with competitors, find gaps, "what do the top apps do" | `competitor-analysis` |
| Understand what users say, reply to reviews | `review-insights` |
| Fix a low or falling rating | `rating-recovery` |
| Launch in other countries or languages, translate the listing | `localization` |
| Size up a category or chart, find a niche, spot rising apps | `category-scan` |
| Plan screenshots, captions, icon, preview video | `screenshot-optimization` |
| Write What's New / release notes | `release-notes` |
| Check Data safety or App Privacy labels, permissions, SDK disclosures | `data-safety-check` |
| Create or fix a privacy policy or terms | `privacy-policy` |
| Meet the account deletion requirement | `account-deletion` |
| Fix ads revenue issues tied to app-ads.txt, "AdMob app-ads.txt not found" | `app-ads-txt` |
| Get a website, support page or landing page for the app | `app-website` |
| Prepare a launch or a big update end to end | `launch-checklist` |
| Look at all apps of one developer, cross-promotion, which app to invest in | `developer-portfolio` |

## Common combinations

- "My downloads dropped": `aso-audit`, then `keyword-rank-check` for the main terms, then `review-insights` for the newest reviews.
- "I'm launching next month": `launch-checklist` (it calls the others in order).
- "My app was rejected for privacy": `data-safety-check`, then `privacy-policy`.
- "Rewrite my listing": `keyword-research` first if no target keywords exist, then `metadata-optimization`.

## When it is unclear

Ask one question, the one that changes the route. Usually: "Which app (store link
or id), and what do you want to improve: visibility in search, conversion of
visitors, ratings, or store compliance?"

## Rules all skills share

Read [references/output-contract.md](references/output-contract.md). In short:
score only what was observed, cite evidence for every finding, never invent
search volume, check every proposed text with `scripts/check_metadata.py`.
