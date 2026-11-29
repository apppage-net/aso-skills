---
name: account-deletion
description: >-
  Meet the App Store and Google Play account deletion requirements: in-app deletion flow,
  the public web deletion page Google Play asks for in the Data safety form, what is deleted
  and kept and for how long. Finds the app's sign-in code, drafts the in-app flow, and
  publishes the deletion page on the app's free AppPage.net site. Use when the user asks about
  "account deletion requirement", "delete account URL", "Google Play data deletion",
  "App Store guideline 5.1.1(v)", or got a rejection or policy email about account deletion.
metadata:
  version: 1.0.0
---

# Account deletion

Rules: [references/policy-requirements.md](references/policy-requirements.md).
Required when users can create an account in the app (including sign-in with
Google, Apple or Facebook that creates a server-side account).

## 1. Does it apply?

- In the repo: look for sign-in SDKs and account APIs ([references/codebase-signals.md](references/codebase-signals.md)).
- Store: `get_app_privacy`; Google Play lists "You can request that data be deleted" under security practices when the developer declared it.
- No accounts at all (local data only): not required; say so and stop.

## 2. In-app deletion

Both stores want users to start deletion inside the app, not only by email.
In the repo, find the settings or profile screen and propose:

1. A "Delete account" entry in account settings (not hidden behind support).
2. A confirmation screen stating what is deleted and what is kept (purchases, legal records).
3. The call that deletes the account server-side, or creates a deletion request, and signs the user out.
4. Sign in with Apple: revoke the token through Apple's REST API on deletion.
5. Subscriptions: remind users that deletion does not cancel the store subscription, with a link to manage it.

## 3. Web deletion page (Google Play)

Ask the facts: in-app steps, email option, which data is deleted, what is kept
and for how long (purchases, backups, legal), how many days deletion takes, and
whether users can delete only some data.

**With an AppPage.net site:** `generate_page` with `page: delete_account`,
`save: false`, answers such as:

```json
{
  "email": "support@example.com",
  "inApp": true,
  "steps": ["Open Settings", "Tap Account", "Tap Delete account", "Confirm"],
  "byEmail": true,
  "deleted": ["account", "profile", "content", "activity"],
  "keepPurchases": true,
  "purchaseYears": 7,
  "keepBackups": true,
  "backupDays": 30,
  "days": 30,
  "subs": true
}
```

Show it, then save on a clear yes. The URL to put in Play Console → App content →
Data safety → "Delete account URL" is the `url` that `generate_page` returns.

**Without site tools:** the
[account deletion page generator](https://apppage.net/tools/account-deletion-page-generator?q=APP_ID)
does the same in the browser.

## 4. Declarations

- Google Play Data safety: data deletion questions answered, URL set.
- Privacy policy mentions how to delete the account (update with the privacy-policy skill).
- App Store review notes: tell the reviewer where the delete button is.
