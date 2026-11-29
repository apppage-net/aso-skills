# Reading the app's codebase

When the skills run inside the app's repository, the code is the most reliable
source of what the app does and collects. Read it before asking the user
questions it can answer. Never send code or secrets anywhere; only summarize.

## Store metadata already in the repo

| Path | What it holds |
|---|---|
| `fastlane/metadata/<locale>/` (iOS) | `name.txt`, `subtitle.txt`, `keywords.txt`, `description.txt`, `promotional_text.txt`, `release_notes.txt` |
| `fastlane/metadata/android/<locale>/` | `title.txt`, `short_description.txt`, `full_description.txt`, `changelogs/` |
| `metadata/`, `store/`, `aso/` | Hand-made copies of listing text |

If present, treat them as the current listing (the iOS subtitle and keyword field
are otherwise invisible) and propose changes as diffs to those files.

## Features and wording

- iOS: `Localizable.strings`, `*.xcstrings` String Catalogs, `Info.plist` (`CFBundleDisplayName`, `NS*UsageDescription` strings that explain each permission, URL schemes, shortcut items).
- Android: `res/values*/strings.xml`, `AndroidManifest.xml` (activities, intent filters, deep links).
- Flutter: `lib/l10n/*.arb`. React Native / Expo: `app.json`, `app.config.*`, i18n JSON files.
- Onboarding screens, paywall copy and empty states name the features users see.

## Data collected (for data safety, privacy labels and the privacy policy)

| Signal | Where | Means |
|---|---|---|
| Permissions | `AndroidManifest.xml` `uses-permission`; iOS `NS*UsageDescription` keys | Location, camera, microphone, contacts, photos, health, Bluetooth, tracking |
| Ads SDKs | Gradle/CocoaPods/SPM/pubspec/package.json: `play-services-ads`, `GoogleMobileAds`, AppLovin, Unity Ads, ironSource, Meta Audience Network | Device IDs shared for advertising; app-ads.txt needed; ATT prompt on iOS |
| Analytics / crash | Firebase Analytics, Crashlytics, Sentry, Amplitude, Mixpanel, AppsFlyer, Adjust | App interactions, diagnostics, device IDs; attribution SDKs usually mean tracking on iOS |
| Sign-in | Firebase Auth, Sign in with Apple, Google Sign-In, Facebook Login, own backend | Accounts exist: account deletion is required |
| Payments | StoreKit, Play Billing, RevenueCat, Stripe | Purchase history |
| Backend calls | API base URLs, upload code | User content leaves the device |

List each finding with the file it came from. If the code and the store
declaration disagree, that is a finding for the data-safety-check skill.
