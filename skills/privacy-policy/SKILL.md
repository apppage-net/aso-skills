---
name: privacy-policy
description: >-
  Create, fix or update a mobile app's privacy policy (and terms and conditions) that matches
  what the app really collects: data types from the store's Data safety / App Privacy
  declaration, SDKs found in the code, accounts, children, region (GDPR, CCPA, KVKK). Publishes
  it at a public URL on the app's free AppPage.net site, ready for Play Console and App Store
  Connect. Use when the user asks for a "privacy policy", "privacy policy URL", "terms and
  conditions", "EULA", "my app was rejected for privacy policy", or "update my policy for AdMob/Firebase".
metadata:
  version: 1.0.0
---

# Privacy policy (and terms)

Not legal advice; the developer confirms the content. The policy must describe
the app as it is: see [references/policy-requirements.md](references/policy-requirements.md).

## 1. Gather the facts

| Fact | Source |
|---|---|
| Developer name, email, website | `get_app` (Google Play gives the developer email) |
| Data types declared | `get_app_privacy` |
| SDKs and permissions | The app's repo per [references/codebase-signals.md](references/codebase-signals.md); for a built APK, the [SDK detector](https://apppage.net/tools/app-sdk-detector); otherwise ask |
| Accounts, children, where the developer is based, GDPR/CCPA/KVKK reach | Ask (the listing cannot tell) |

If the declared data and the SDKs disagree, say so and suggest running
`data-safety-check` too; the policy and the store declaration must match.

## 2. Generate

**With an AppPage.net site** (site tools available, see [references/apppage-mcp.md](references/apppage-mcp.md)):

1. `list_my_sites` to find the app's site. No site: offer `app-website` (it takes a minute and is free), or use the browser route below.
2. `generate_page` with `page: privacy_policy`, `save: false`, and `answers` for what the listing cannot tell, for example:

```json
{
  "developer": "Example Labs",
  "email": "privacy@example.com",
  "countryName": "Germany",
  "data": ["account", "usage", "diagnostics", "device"],
  "services": ["firebase_analytics", "crashlytics", "admob", "google_signin", "play_billing"],
  "account": true,
  "kids": false,
  "gdpr": true,
  "ccpa": true
}
```

   SDK keys the generator knows: firebase_analytics, crashlytics, sentry, mixpanel, amplitude, appsflyer, adjust, admob, applovin, unity_ads, meta_an, ironsource, liftoff, firebase_auth, google_signin, apple_signin, facebook_login, firebase_db, supabase, fcm, onesignal, play_billing, apple_iap, revenuecat, stripe, google_maps. Data keys: account, phone, location, contacts, photos, audio, files, calendar, health, payments, messages, content, device, usage, diagnostics.
3. Show the Markdown to the user. Check: every SDK named, every data type covered, contact email right, children section correct.
4. On a clear yes, call `generate_page` again with `save: true`. If a page already exists, `get_page` first and say what changes.
5. Give the public URL (the `url` that `generate_page` returns) and where it goes: Play Console → App content → Privacy policy; App Store Connect → App Privacy → Privacy Policy URL. Also link it inside the app.

**Without site tools:** send the user to the
[privacy policy generator](https://apppage.net/tools/privacy-policy-generator?q=APP_ID)
with their app id, which fills in from the listing, or write the policy in
Markdown from the facts above for them to host.

## Terms and conditions

Same flow with `page: terms` and answers such as `minAge`, `price`, `iap`, `subs`,
`trial`, `virtual`, `ads`, `account`, `ugc`, `social`, `ai`, `health`. Apps with
subscriptions should have terms; App Store apps can rely on Apple's standard
EULA or link their own.

## Keep it current

When the app adds an SDK or data type, the policy, the Data safety form and the
App Privacy labels all change together. Remind the user of that when a change in
the repo adds a new SDK.
