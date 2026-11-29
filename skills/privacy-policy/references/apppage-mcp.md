# AppPage.net MCP: tool reference for these skills

Every skill in this repository reads live store data through the AppPage.net MCP
server. This file says what each tool returns, what no tool returns, and how to
spend the daily call budget.

## Connecting

| Setup | Endpoint | What works |
|---|---|---|
| Installed as a plugin (bundled `.mcp.json`) | `https://apppage.net/mcp` | All store data tools, 50 calls a day, no account |
| Free API key from [apppage.net/panel/api-keys](https://apppage.net/panel/api-keys) | `https://apppage.net/mcp` with `Authorization: Bearer <key>` | 1,000 calls a day. Tick "Can change my sites" for the site tools |
| Connected account (OAuth) | `https://apppage.net/mcp/account` | Store data tools plus the site tools, after login and consent |

Claude Code with a key:

```bash
claude mcp add --transport http apppage https://apppage.net/mcp --header "Authorization: Bearer YOUR_KEY"
```

If a tool call fails with a quota or authorization message, tell the user which
of the rows above fixes it. Never ask the user to paste a key into the chat.

## Store data tools (no account needed)

`store` is `google_play` (default) or `app_store`. Android apps are identified by
package name (`com.duolingo`), iPhone/iPad apps by numeric App Store id
(`570060128`). `country` is a two-letter code and defaults to `US`.

| Tool | Arguments | Returns |
|---|---|---|
| `search_apps` | `query`, `store`, `country`, `limit` (1-30) | The store's live search results **in store order**: app id, title, developer, developer id (iOS), rating, price, a short summary |
| `get_app` | `app_id` | Title, developer, developer email and website, category, rating, rating count, star histogram (iOS), installs (Android), price, in-app purchases and ads (Android), version, size, minimum OS, content rating, languages (iOS), release and update dates, summary/short description (Android), description (first 2,000 characters), what's new |
| `find_alternatives` | `app_id`, `limit` (1-10) | The store's own "similar apps" list with rating, price, installs (Android) and last update |
| `browse_category` | `category`, `chart` (`top_free`, `top_paid`, `grossing`), `store`, `country`, `limit` (1-30) | A live top chart, overall or in one category, in chart order |
| `get_app_reviews` | `app_id`, `sort` (`most_relevant`, `newest`, `rating`), `stars` (1-5), `country`, `limit` (1-30) | Reviews with stars, date, text, app version; helpful votes and developer reply (Google Play); review title (App Store) |
| `get_app_privacy` | `app_id` | Android: Google Play data safety (data shared, data collected, purposes, optional or not, security practices, privacy policy URL) and the permissions the app requests, grouped. iOS: App Privacy labels (used to track you, linked to you, not linked to you) |
| `get_developer_apps` | `developer` or `developer_id` (iOS), `store`, `country`, `limit` (1-60) | Every app one developer publishes |

Category ids: Google Play uses `game_puzzle`, `health_and_fitness`, `education`;
the App Store uses `games_puzzle`, `photo_and_video`, `education`.

## Site tools (account or key with "Can change my sites")

These manage the user's free app website at `{subdomain}.apppage.net`, which
hosts the pages the stores ask for.

| Tool | Use |
|---|---|
| `list_my_sites`, `get_site` | Which sites exist, which pages are filled in, current app-ads.txt |
| `check_subdomain`, `create_site` | Make a site for a published app from its store listing |
| `generate_page` | Privacy policy, terms, account deletion or support page from AppPage.net's templates, filled from the listing plus the user's answers. `save=false` returns Markdown for review without publishing |
| `get_page`, `set_page` | Read or replace a page (Markdown or HTML) |
| `set_app_ads_txt` | Write `app-ads.txt` (validated; `mode=append` adds only new records) |
| `refresh_site_from_store` | Re-read name, icon, screenshots and description from the store |
| `add_changelog_entry`, `get_modules`, `set_module` | Release notes page and the site's other modules |

Every site tool that writes changes a public page. Show the user what will be
published and get a clear yes first.

## What no tool returns

Do not infer these, do not score them from memory, and do not present guesses as data:

| Not available | Where it matters | What to do |
|---|---|---|
| Search volume, keyword difficulty, popularity scores | Keyword research | Use the competition signals in [keyword-signals.md](keyword-signals.md) and label them as signals, not volume |
| Store autocomplete suggestions | Keyword research | Generate candidates, then check each with `search_apps` |
| iOS subtitle, iOS keyword field, promotional text | Audits, metadata | Ask the user for their own app; mark "Not assessed" for others |
| Screenshots, icon, preview video content | Creative audits | Ask the user for images or a store link they can open; otherwise "Not assessed" |
| Downloads and revenue (beyond Google Play install bands) | Market sizing | Use install bands, rating counts and chart positions as relative signals |
| Ranks below position 30 | Rank checks | Report "not in the top 30", never a number |
| Historical ranks, rating history | Trends | Save today's results in the project (see [output-contract.md](output-contract.md)) and compare next time |
| App Store Connect / Play Console analytics, conversion rate | Conversion advice | Ask the user for their console numbers |

## Spending the call budget

Anonymous use is 50 calls a day. Plan calls before making them and say the plan
when a task needs more than 10.

- Reuse results already in the conversation or saved in `aso/` files.
- One `get_app` per app. `search_apps` already gives titles and ratings for up to 30 apps.
- Rank checks: one `search_apps` call per keyword per country with `limit: 30`.
- Reviews: one call with `stars: 1` and one with `sort: newest` usually covers a diagnosis.
- If the budget runs out mid-task, report what was collected, what is missing, and the key option above.

## Data freshness

Results carry `data_as_of` when served from a recent copy. Mention the date when
it is older than a few days and the conclusion depends on it (an update date, a
rating change).
