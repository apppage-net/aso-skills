---
name: data-safety-check
description: >-
  Check an app's Google Play Data safety section or App Store App Privacy labels against what
  the app really does: the Android permissions it requests, the SDKs in its code (ads,
  analytics, crash reporting, sign-in, payments) and its privacy policy. Finds missing or wrong
  declarations that cause rejections, policy warnings and lost user trust, and drafts the
  corrected answers. Use when the user asks to "check my data safety", "privacy labels",
  "App Privacy", "Google Play data safety rejected", "what do I declare for AdMob/Firebase",
  or "compare my app's privacy with competitors".
metadata:
  version: 1.0.0
---

# Data safety and privacy labels check

Not legal advice. The developer is responsible for the declarations; this skill
finds inconsistencies and drafts answers for them to confirm.

## Data

| Source | How |
|---|---|
| Declared (store) | `get_app_privacy`: Google Play data shared / collected with purposes and security practices, permissions, privacy policy URL; or Apple's labels |
| Real (code) | In the app's repo: permissions, SDKs and sign-in per [references/codebase-signals.md](references/codebase-signals.md). Without the repo, ask which SDKs the app uses |
| Policy text | Ask the user for it, or read the AppPage.net page with `get_page` if the site is theirs |
| Peers (optional) | `get_app_privacy` for 2 competitors from `find_alternatives`, to show what similar apps declare |

## Checks

1. **Permission without a declaration** (Android): e.g. `ACCESS_FINE_LOCATION` but no Location data type; `READ_CONTACTS` but no Contacts; `RECORD_AUDIO` but no Audio.
2. **SDK without a declaration:**
   - Ads SDKs (AdMob, AppLovin, Unity, ironSource, Meta): Device or other IDs collected **and shared** for Advertising; on iOS usually "Used to track you" (Identifiers, Usage data) and an App Tracking Transparency prompt.
   - Analytics / crash (Firebase Analytics, Crashlytics, Sentry): App interactions, Diagnostics, Crash logs, Device IDs.
   - Attribution (AppsFlyer, Adjust): tracking on iOS.
   - Sign-in: Email, Name, User IDs; account deletion becomes mandatory (see account-deletion).
   - Payments: Purchase history.
3. **"No data collected / shared" while any of the above exists**: the most common rejection.
4. **Security practices** (Google Play): "encrypted in transit" only if all traffic is HTTPS; "you can request deletion" only if a deletion path exists.
5. **Privacy policy**: URL present, public, the same developer name, and mentions every data type declared. Missing policy → privacy-policy skill.
6. **Declaration without a cause**: declared types nothing in the code collects. Over-declaring is safer than under-declaring, but it costs trust; flag and let the user decide.

## Output

```markdown
# Data safety check: <App> (<store>), <date>
Declared via AppPage.net from the live listing; code evidence from <repo or user>.

| # | Severity | Finding | Evidence | Fix |
|---|---|---|---|---|
| 1 | High | Ads SDK present, no data shared declared | `play-services-ads` in app/build.gradle; Data safety: shared = none | Declare Device or other IDs: collected + shared, Advertising or marketing |

## Draft answers
(Google Play form sections or Apple label categories, filled)

## Compared with similar apps (optional)
```

Severity: High = likely rejection or policy strike; Medium = mismatch users or
reviewers may notice; Low = wording or over-declaration.

See [references/policy-requirements.md](references/policy-requirements.md) for the store rules behind each check.
