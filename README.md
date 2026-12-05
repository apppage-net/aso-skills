# ASO & App Launch Skills

Agent skills for **App Store Optimization** and **app launch** on Google Play and
the App Store, for Claude Code, Claude, Codex, Cursor, Gemini CLI and any client
that reads Agent Skills. Every skill works on **live store data** from the free
[AppPage.net MCP server](https://github.com/apppage-net/apppage-mcp), which is
bundled with the plugin: no API key, no signup.

They cover the whole path from an empty listing to a compliant, ranking app:
audits, keyword ranks by country, metadata checked by a script, competitors,
reviews, ratings, charts, localization, screenshots, release notes, **and** the
store requirements that block launches: Data safety and App Privacy labels,
privacy policy, account deletion page and app-ads.txt.

## Install

**Claude Code (plugin, includes the MCP server)**

```
/plugin marketplace add apppage-net/aso-skills
/plugin install apppage-aso-skills@apppage
```

**Any Agent Skills client (Claude Code, Codex, Cursor, others)**

```bash
npx skills add apppage-net/aso-skills
```

Then connect the data source if your client did not get it from the plugin:

```bash
claude mcp add --transport http apppage https://apppage.net/mcp
```

In Claude.ai or ChatGPT, add the plugin instead:
[Claude directory](https://claude.ai/directory/apppage-net) ·
[ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6afc829ae1a8819198b8ce5f13504ddc). Other clients (Cursor, VS Code, Windsurf): see
[apppage-mcp](https://github.com/apppage-net/apppage-mcp#connect).

**Gemini CLI**

```bash
gemini extensions install https://github.com/apppage-net/aso-skills
```

## Try it

```
/aso                                       routes any request to the right skill
"Run an ASO audit for com.duolingo in the US"
"Where does my app 1286609883 rank for 'learn spanish' in US, GB and DE?"
"Find keywords for my habit tracker on Google Play UK"
"Rewrite my App Store name, subtitle and keyword field"
"What do users complain about in my app lately?"
"Is the puzzle games category too crowded for an indie?"
"Check my data safety form, the app uses AdMob and Firebase"
"I need a privacy policy and a delete account URL for Google Play"
"AdMob says app-ads.txt not found"
"I'm launching next week, what do I need?"
```

## Skills

### ASO

| Skill | What it does |
|---|---|
| [`aso`](skills/aso) | Router: picks the right skill for any app-store request |
| [`app-context`](skills/app-context) | One file of facts about the app, filled from the listing and the codebase, read by every other skill |
| [`aso-audit`](skills/aso-audit) | 0-100 score over the factors that could be observed, evidence for each, prioritized fixes |
| [`keyword-research`](skills/keyword-research) | Candidates from listing, reviews and competitors, scored on live search results, honest about volume |
| [`keyword-rank-check`](skills/keyword-rank-check) | Live positions for keywords in several countries, who ranks above, change since last check |
| [`metadata-optimization`](skills/metadata-optimization) | Title, subtitle, keyword field, short and full description, checked against store limits and policy |
| [`competitor-analysis`](skills/competitor-analysis) | Real competitors, keyword gap, strength, cadence, and what their users complain about |
| [`localization`](skills/localization) | Which markets first, local keywords checked in the local store, localized fields |
| [`category-scan`](skills/category-scan) | Top free / paid / grossing charts read for concentration, weak leaders and niches; app idea verdict |

### Conversion and ratings

| Skill | What it does |
|---|---|
| [`screenshot-optimization`](skills/screenshot-optimization) | Slot-by-slot storyboard and captions from review language and competitor positioning; icon and video |
| [`review-insights`](skills/review-insights) | Themes with counts, bugs by version, feature requests, words users love, reply drafts |
| [`rating-recovery`](skills/rating-recovery) | Why the rating fell, the fix order, store-compliant rating prompts, re-check plan |
| [`release-notes`](skills/release-notes) | What's New from git history, within limits, naming fixes users asked for |
| [`developer-portfolio`](skills/developer-portfolio) | All apps of a developer: what to fix, grow or retire, cross-promotion |

### Store requirements and launch

| Skill | What it does |
|---|---|
| [`data-safety-check`](skills/data-safety-check) | Data safety / App Privacy declarations against permissions, SDKs in the code and the policy |
| [`privacy-policy`](skills/privacy-policy) | Privacy policy and terms that match the app, published at a public URL |
| [`account-deletion`](skills/account-deletion) | In-app flow and the web deletion page Google Play asks for |
| [`app-ads-txt`](skills/app-ads-txt) | Finds why ad networks can't read app-ads.txt, fixes it, hosts it free if there is no website |
| [`app-website`](skills/app-website) | Free app website with privacy, terms, deletion and support pages, app-ads.txt and optional modules |
| [`launch-checklist`](skills/launch-checklist) | Every launch step in order, checked with data, each failed item mapped to a skill |

## How these skills differ

- **Evidence or nothing.** A factor without data is "Not assessed", never a guessed score. Every finding cites a rank with country and date, a character count, a rating or a review. No invented search volume or difficulty numbers: keyword work uses competition and demand signals read from the store's actual results ([references/keyword-signals.md](references/keyword-signals.md)).
- **Checked text.** Proposed metadata goes through [`scripts/check_metadata.py`](scripts/check_metadata.py): character limits, Apple keyword-field rules (repeats, plurals, wasted words), Google Play title policy (no "best", "free", "#1", emoji, ALL CAPS) and stuffing.
- **Your code is a source.** Inside the app's repository the skills read fastlane metadata, strings, permissions and SDKs ([references/codebase-signals.md](references/codebase-signals.md)), so the iOS keyword field, data declarations and privacy policy rest on facts.
- **Store compliance included.** Launches fail on privacy and policy more often than on keywords. Those skills come with the data and the tools to fix and publish.
- **Free data, budget-aware.** 50 calls a day without an account, 1,000 with a free key. Skills plan their calls and say when a task needs more.
- **History in your repo.** Rank checks, audits and listings are saved as dated files under `aso/`, so the next run compares.

## Data and limits

| | |
|---|---|
| Data | Live from Google Play and the App Store through [AppPage.net](https://apppage.net/developers) |
| Without account | 50 tool calls a day, store data only |
| Free API key | 1,000 calls a day ([apppage.net/panel/api-keys](https://apppage.net/panel/api-keys)); tick "Can change my sites" for the site tools |
| Not available anywhere | Search volume, iOS subtitle and keyword field of other apps, console analytics. See [references/apppage-mcp.md](references/apppage-mcp.md) |

Browser tools for the steps that need one (App Store ranks to 100, APK SDK
detection, screenshot generator...): [references/apppage-web-tools.md](references/apppage-web-tools.md).

## Repository layout

```
skills/<name>/SKILL.md        the skills (references/ and scripts/ inside are generated copies)
references/                   shared reference files (source)
scripts/check_metadata.py     listing checker, standard library only
scripts/sync.py               copies shared files into each skill
scripts/validate.py           checks frontmatter, links, router, manifests, evals
evals/                        one scenario file per skill: query and expected behavior
.claude-plugin/               Claude Code plugin and marketplace
.mcp.json                     bundled AppPage.net MCP server
gemini-extension.json         Gemini CLI extension
```

## Related

- [apppage-mcp](https://github.com/apppage-net/apppage-mcp): the MCP server's docs and client setup ([Glama](https://glama.ai/mcp/connectors/net.apppage/app-data), [MCP Registry](https://registry.modelcontextprotocol.io/v0/servers?search=net.apppage))
- [app-ads-txt-validator](https://github.com/apppage-net/app-ads-txt-validator): app-ads.txt CLI, library and GitHub Action

Contributions welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). MIT licensed.
