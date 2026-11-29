---
name: app-website
description: >-
  Give a published Google Play or App Store app a free website at yourapp.apppage.net in a
  few minutes: landing page from the store listing (icon, screenshots, description, store
  buttons) plus the pages stores ask for (privacy policy, terms, account deletion, support
  URL), app-ads.txt, and optional changelog, feedback board, beta sign-up, press kit and status
  page. Use when the user asks for "a website for my app", "landing page", "support URL",
  "marketing URL", "where do I host my privacy policy", or needs a developer website for app-ads.txt.
metadata:
  version: 1.0.0
---

# App website

Needs the AppPage.net site tools: an account connection or an API key with
"Can change my sites" (see [references/apppage-mcp.md](references/apppage-mcp.md)).
Creating a site is free. If the tools are missing, explain the setup in one line
and offer the browser route: [apppage.net](https://apppage.net).

## 1. Create

1. App id and store from the user (or `search_apps`).
2. Propose 2-3 short addresses from the app name (3-14 lowercase letters, digits, hyphens) and `check_subdomain` each.
3. Confirm the address with the user, then `create_site` (`store`, `app`, `subdomain`; `country` for App Store apps not in the US store). It fills from the listing.

## 2. Fill the required pages

| Page | Why | Skill |
|---|---|---|
| Privacy policy | Required by both stores | `privacy-policy` |
| Account deletion | Google Play, if users have accounts | `account-deletion` |
| Support | App Store Support URL | below |
| Terms | Subscriptions, user content, paid apps | `privacy-policy` (terms section) |

Support page: `generate_page` with `page: support`, `save: false`, answers such
as `email`, `reply` (`24h`, `2d` or `3d`), `purchases`, `subs`, `account`, `bugs`,
and `custom` FAQ entries (`[{"q": "...", "a": "..."}]`) from the top questions in
reviews. Show, then save on a yes.

## 3. Optional modules

`get_modules` shows them; `set_module` turns one on. Suggest only what fits:
changelog (release notes page and RSS; pairs with `release-notes`), feedback
board, bug report form, beta sign-up (TestFlight / Play testing links), promo
codes, press kit, status page, remote config (force update), App Links /
Universal Links files (`set_app_links`). Own domain: `set_custom_domain` (Pro plan; `get_plan` shows the plan).

## 4. Connect it to the stores

- Google Play Console: Store settings → Website; privacy policy and deletion URLs under App content.
- App Store Connect: Marketing URL and Support URL on this site; privacy policy URL under App Privacy.
- If the app shows ads, add app-ads.txt (`app-ads-txt` skill).

Every write is public. Show what will be published and get a clear yes before each one.
