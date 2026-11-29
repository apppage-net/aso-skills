---
name: release-notes
description: >-
  Write App Store "What's New" and Google Play release notes from the app's git history or a
  list of changes: user-facing, specific, within the character limits, localized, and naming
  fixes for issues users complained about in reviews. Can also publish the entry to the app's
  AppPage.net changelog page. Use when the user asks to "write release notes", "what's new
  text", "changelog for this version", "update notes", or prepares an app release.
metadata:
  version: 1.0.0
---

# Release notes

## Inputs

- The changes: in the app's repo, `git log <last-release-tag>..HEAD --oneline` (ask for the last tag if there are none, or use the date of the store's last update from `get_app`). Otherwise the user's list.
- The version number.
- Optional: the newest 1-star reviews (`get_app_reviews` `sort: newest`, `stars: 1`, limit 20) to see which complaints this release fixes.

## Writing rules

- User-facing only: drop refactors, CI, dependency bumps, unless they change behaviour users notice (speed, size, battery).
- Lead with the most valuable change. Be specific: "Sync no longer duplicates entries on iPad" beats "Bug fixes and improvements".
- If a fix answers a review theme, say it plainly; users who complained see it.
- Google Play: at most 500 characters per language. App Store: 4,000, but the first 2-3 lines are what people see.
- No claims that need proof, no marketing superlatives.
- Same language as the storefront; produce each language the listing supports if asked.
- Check lengths with `python3 scripts/check_metadata.py --store google_play --release-notes "<text>"` or `--store app_store --whats-new "<text>"`.

## Template

```
<Headline change in one line>

• <change 2>
• <change 3>
• Fixed: <issue users reported>

<Optional one-line invite: feedback email or "Tell us what to build next">
```

## Publishing (optional)

If the user has an AppPage.net site for the app (`list_my_sites`), offer to add
the entry to its changelog page with `add_changelog_entry` (site, version, date,
notes). Show the exact text and ask before publishing; it is a public page.
In a fastlane repo, offer to write `fastlane/metadata/<locale>/release_notes.txt`
or `fastlane/metadata/android/<locale>/changelogs/<versionCode>.txt`.
