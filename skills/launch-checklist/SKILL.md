---
name: launch-checklist
description: >-
  End-to-end checklist to launch a new app or a major update on Google Play and the App Store:
  store compliance (privacy policy, data safety and privacy labels, account deletion,
  app-ads.txt, support URL), ASO (keywords, metadata, screenshots), ratings setup, release
  notes, links and the first 30 days of checks, run in order with the matching skills. Use when
  the user says "I'm launching my app", "pre-launch checklist", "ready to submit", "launch plan",
  "first app release", or "what do I need before publishing".
metadata:
  version: 1.0.0
---

# Launch checklist

Work through the phases in order. For each item: check it with data when a tool
can, mark ✅ / ❌ / ❓ (unknown), and name the skill that fixes a ❌. Show the
whole table first, then fix items one by one with the user.

## Phase 1 — Store requirements (blocks submission)

| # | Item | How to check | Fix with |
|---|---|---|---|
| 1 | Privacy policy URL, public, matches the app | `list_my_sites` / user / `get_app_privacy` (live apps) | `privacy-policy` |
| 2 | Data safety (Google Play) and App Privacy labels (iOS) match code and SDKs | Code scan + `get_app_privacy` | `data-safety-check` |
| 3 | Account deletion in app + web page (if accounts) | Code scan | `account-deletion` |
| 4 | Support URL (App Store), contact email | Listing / site | `app-website` |
| 5 | app-ads.txt on the developer website (if ads) | `npx app-ads-txt-validator` | `app-ads-txt` |
| 6 | Content rating questionnaire, target audience, ads declaration | User confirms | — |
| 7 | iOS: App Tracking Transparency prompt if tracking; privacy manifest (`PrivacyInfo.xcprivacy`) for required-reason APIs and SDKs | Code scan; [data safety generator](https://apppage.net/tools/data-safety-generator) | `data-safety-check` |
| 8 | Google Play new personal developer accounts: closed test with enough testers for the required period before production | User confirms | — |

## Phase 2 — Listing (decides discovery)

| # | Item | Fix with |
|---|---|---|
| 9 | App context written | `app-context` |
| 10 | Target keywords per main market | `keyword-research` |
| 11 | Title, subtitle / short description, keyword field, description — checked by script | `metadata-optimization` |
| 12 | Screenshot storyboard, first 3 carry the promise | `screenshot-optimization` |
| 13 | Localized listing for priority markets | `localization` |
| 14 | Category and secondary category chosen against competition | `category-scan` |

## Phase 3 — Ratings and feedback

| # | Item | Fix with |
|---|---|---|
| 15 | In-app review prompt after a success moment, not at first launch | `rating-recovery` (prompt plan) |
| 16 | In-app support / feedback path so unhappy users do not go to reviews | `app-website` (bug report form, feedback board) |

## Phase 4 — Launch day

| # | Item |
|---|---|
| 17 | Release notes written (`release-notes`) |
| 18 | One smart link for both stores and campaign links with UTM ([smart app link](https://apppage.net/tools/smart-app-link), [campaign URL builder](https://apppage.net/tools/app-campaign-url-builder)) |
| 19 | Website live with store buttons (`app-website`) |
| 20 | Baseline saved: `keyword-rank-check` on target keywords |

## Phase 5 — First 30 days

- Day 3: `review-insights` on newest reviews; reply to every 1-2 star review with a fix path.
- Day 7 and 14: `keyword-rank-check`; adjust keyword field or short description if not in the top 30 for any target.
- Day 30: `aso-audit` for a full baseline; compare with competitors (`competitor-analysis`).

## Output

The checklist table with status and evidence, then "Blocking: <items>" and the
next item to fix. Save as `aso/launch-<version>.md` in a project.
