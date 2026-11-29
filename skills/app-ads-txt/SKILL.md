---
name: app-ads-txt
description: >-
  Diagnose and fix app-ads.txt for apps that show ads (AdMob, AppLovin MAX, Unity, LevelPlay,
  Meta and other mediation networks): finds the developer website from the store listing,
  validates the live file the way ad networks read it, lists missing DIRECT and RESELLER lines
  for the SDKs in the app, and hosts a correct file for free when the developer has no website.
  Use when the user sees "app-ads.txt not found", "AdMob app-ads.txt", "limited ad serving",
  "ads.txt for my app", "low fill rate", or adds a new ad network.
metadata:
  version: 1.0.0
---

# app-ads.txt

Rules: [references/policy-requirements.md](references/policy-requirements.md).

## 1. Find the website the networks check

`get_app` → `developer_website`. That domain's root must serve the file:
`https://<domain>/app-ads.txt`. If the listing has no website, step 4.

Common trap: the website is `https://example.com/myapp/` — networks still read
`https://example.com/app-ads.txt` (the root), not the folder.

## 2. Validate the live file

In a terminal (the user's or yours if allowed):

```bash
npx app-ads-txt-validator <domain-or-app-id> --pub pub-XXXXXXXXXXXXXXXX
```

It reports: file missing, HTML instead of text, redirects to another domain,
`ca-app-pub-` instead of `pub-`, wrong relationship field, duplicates, and
whether the AdMob publisher id is listed as DIRECT. Without a terminal, use the
[app-ads.txt checker](https://apppage.net/tools/app-ads-txt-checker?site=DOMAIN&pub=PUB_ID).

## 3. Which lines are needed

- AdMob: `google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0` (publisher id from AdMob → Settings; never the `ca-app-pub-...~...` app id).
- Each mediation network gives its own lines in its dashboard (AppLovin, Unity, LevelPlay/ironSource, Meta, Mintegral, Liftoff, Pangle...). Ask the user to paste them; never invent publisher ids.
- Ad SDKs in the code ([references/codebase-signals.md](references/codebase-signals.md)) or found by the [SDK detector](https://apppage.net/tools/app-sdk-detector?q=APP_ID) tell which networks need lines.
- One file serves every app that lists the same website.

## 4. Fix or host

- **Own website:** give the corrected file and where to put it (web root, served as `text/plain`, status 200, no redirect to another domain).
- **No website, or no access to it:** host it on the app's free AppPage.net site.
  1. `list_my_sites`; if none, create one with the app-website skill.
  2. Show the lines, then `set_app_ads_txt` with `mode: append` (or `replace` to start over) on a clear yes. The tool validates and saves nothing if a line has an error.
  3. Set the site as the developer website: Google Play Console → Store settings → Store listing contact details → Website; App Store Connect → Marketing URL (Support URL on the same site).
  4. Validate again with the tool from step 2.

## 5. After the fix

AdMob re-crawls in about 24 hours; the user can ask it to check again under
Apps → app-ads.txt. Fill rate recovers after that. Remind the user that when a
new network is added to mediation, its lines must be added too.
