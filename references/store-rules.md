# Store metadata rules

Limits are characters, not bytes. Check every proposal with
`python3 scripts/check_metadata.py` before showing it (see the script's `--help`).

## App Store (iOS, iPadOS)

| Field | Limit | Indexed for search | Notes |
|---|---|---|---|
| App name | 30 | Yes, strongest | Brand plus the most important keyword. Can change only with a new version |
| Subtitle | 30 | Yes | Benefit plus a second keyword. New version needed |
| Keyword field | 100 | Yes, hidden | Comma-separated, no spaces after commas. Changes with a new version |
| Promotional text | 170 | No | Can change any time without review. Good for offers and events |
| Description | 4,000 | No | Written for people who already opened the page |
| What's New | 4,000 | No | |
| In-App Event name / short / long | 30 / 50 / 120 | Events are searchable | |

Keyword field rules that are easy to get wrong:

- Do not repeat a word already in the name or subtitle. Apple combines the three fields; a repeat wastes characters.
- Use the singular or the plural, not both. Apple matches both forms in most languages.
- Leave out the category name, "app", "free", "iPhone" and competitor brand names (brand names can get the app rejected).
- Single words combine into phrases ("photo,editor" also covers "photo editor"), so separate words beat full phrases unless the phrase order matters.
- Each storefront has its own fields per localization, and some countries index more than one localization (for example the US storefront also indexes English (UK) and Spanish (Mexico)). This gives extra keyword space; see the localization skill.

Ranking signals Apple uses beyond text: download velocity, conversion from search, ratings and their recency, and engagement and retention. Metadata gets the app into the results; those signals decide its position.

## Google Play

| Field | Limit | Indexed for search | Notes |
|---|---|---|---|
| App name (title) | 30 | Yes, strongest | |
| Short description | 80 | Yes | Shown on the listing and in some search layouts |
| Full description | 4,000 | Yes | Write naturally; repeat the main keywords a few times, never as lists |
| Release notes | 500 | No | |
| Promo content / LiveOps | varies | Shown in Play surfaces | |

Google Play metadata policy (rejections and lower visibility):

- No emoji, emoticons or repeated special characters in the title, icon or developer name.
- No ALL CAPS unless it is the brand.
- No ranking, performance, price or promotional words in the title, icon or developer name: "best", "#1", "top", "free", "new", "hot", "download now", prices or promotions. Keep them out of the short description too; Google discourages calls to action there.
- No keyword stuffing, no lists of keywords, no unattributed user testimonials in the description.
- No misleading references to other apps or brands.

Google ranks on text relevance (title, short and full description), installs and install velocity, ratings, reviews and their text, retention and uninstall rate, and Android vitals (crash and ANR rates).

## Both stores

- Write for a human first. The text a person reads decides conversion, and conversion feeds ranking.
- Every claim must be true and checkable: awards, user counts, "#1" and press quotes need a source the user confirms.
- Do not use competitor names in metadata.
- Screenshots: up to 10 per device on the App Store (the first three show in search results); up to 8 phone screenshots on Google Play. Captions drive conversion. Since 2025 ASO tools have reported that Apple reads caption text as a ranking signal; Apple has not documented it, so put the main keyword in the first captions where it reads naturally and do not rely on it.
