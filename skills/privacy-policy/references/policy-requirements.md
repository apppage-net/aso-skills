# Store policy requirements developers trip over

This is a working checklist, not legal advice. Policies change; when a rule
decides a launch, link the user to the store's own policy page and say the date
you checked it.

## Privacy policy

| Store | Rule |
|---|---|
| Google Play | Every app needs a privacy policy URL in Play Console and inside the app if it handles personal or sensitive data. The page must be public, not a PDF, not geofenced, and name the developer as in the listing |
| App Store | Every app needs a privacy policy URL in App Store Connect and an accessible link inside the app |

The policy must match what the app really collects, including SDKs (analytics,
ads, crash reporting, sign-in, payments). A policy that says "we collect nothing"
next to an ads SDK is a common rejection and complaint.

## Data disclosures

| Store | Form | Common mismatch |
|---|---|---|
| Google Play | Data safety section | Permissions or SDKs that collect data (location, contacts, device IDs for ads) not declared; "data is not shared" while an ads SDK shares device IDs |
| App Store | App Privacy labels ("nutrition labels") | Tracking not declared while an ads or attribution SDK tracks; no App Tracking Transparency prompt while declaring tracking |

## Account deletion

| Store | Rule |
|---|---|
| App Store | Apps that let users create an account must let them start account deletion inside the app (since June 30, 2022) |
| Google Play | Apps that let users create an account must offer deletion inside the app **and** on a web page reachable without reinstalling the app; the URL goes in the Data safety form |

The web page must explain how to request deletion, which data is deleted, which
is kept and for how long.

## app-ads.txt

For apps that show ads: the ad networks read `app-ads.txt` from the root of the
**developer website** listed in the store (`https://example.com/app-ads.txt`,
also checked on `www.`). Missing or wrong files cut fill rate and revenue.

- Format: `ad system domain, publisher id, DIRECT|RESELLER, optional certification id`.
- AdMob: `google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0`. Use `pub-`, never `ca-app-pub-`.
- Served as plain text with status 200, no redirect to another domain, no HTML error page.
- Every mediation network's lines must be there, as each network asks.

## Families and children

Apps aimed at children (or with children in the target audience on Google Play)
have extra rules: Families policy and approved ad SDKs on Google Play, the Kids
category rules on the App Store, and COPPA in the US. Ask before generating any
page for a children's app.

## Health, finance, VPN, gambling

These categories need extra declarations or licences on both stores. Flag them
and point to the store's policy rather than writing compliance text yourself.
