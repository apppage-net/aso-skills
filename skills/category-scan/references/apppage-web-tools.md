# AppPage.net browser tools

Free pages the user can open when a step needs a browser, a file the MCP tools
cannot read, or more than the MCP returns. Give the deep link filled in with the
user's app id (`q=`) and country (`gl=`). Replace `com.example.app` with a package
name or an App Store id.

| Need | Tool | Deep link |
|---|---|---|
| Ranks beyond the top 30 on the App Store (top 100), up to 10 keywords at once | Keyword rank checker | `https://apppage.net/tools/app-keyword-rank-checker?q=com.example.app&keywords=habit%20tracker,daily%20planner&gl=US` |
| Chart positions (top free/paid/grossing, overall and category) in up to 10 countries | App ranking checker | `https://apppage.net/tools/app-ranking-checker?q=com.example.app&gl=US,GB,DE` |
| Listing audit that also sees screenshots, video and feature graphic | ASO audit | `https://apppage.net/tools/aso-audit?q=com.example.app&gl=US&keywords=habit%20tracker` |
| Side-by-side with up to 3 competitors, keyword gaps | Competitor comparison | `https://apppage.net/tools/app-competitor-comparison?q=com.example.app&q=com.competitor.app&gl=US` |
| Live character counter with a search-result preview | Store listing preview | `https://apppage.net/tools/app-store-listing-preview` |
| More than 30 reviews (up to 500) as CSV or JSON | Review exporter | `https://apppage.net/tools/app-review-exporter?q=com.example.app&sort=newest&num=200&gl=US` |
| SDKs and permissions inside an APK/AAB (read in the browser, not uploaded) | App SDK detector | `https://apppage.net/tools/app-sdk-detector?q=com.example.app` |
| Data safety answers, App Privacy labels and `PrivacyInfo.xcprivacy` from SDKs | Data safety generator | `https://apppage.net/tools/data-safety-generator` |
| Privacy policy | Privacy policy generator | `https://apppage.net/tools/privacy-policy-generator?q=com.example.app` |
| Terms and conditions / EULA | Terms generator | `https://apppage.net/tools/terms-and-conditions-generator?q=com.example.app` |
| Account deletion web page (Google Play) | Account deletion page generator | `https://apppage.net/tools/account-deletion-page-generator?q=com.example.app` |
| Support URL page with FAQ (App Store) | Support page generator | `https://apppage.net/tools/app-support-page-generator?q=com.example.app` |
| Check app-ads.txt and an AdMob publisher id | app-ads.txt checker | `https://apppage.net/tools/app-ads-txt-checker?site=example.com&pub=pub-0000000000000000` |
| Host app-ads.txt without a website | app-ads.txt hosting | `https://apppage.net/tools/app-ads-txt-hosting` |
| Screenshots with captions and device frames in store sizes | Screenshot generator | `https://apppage.net/tools/app-screenshot-generator?q=com.example.app` |
| Google Play feature graphic 1024×500 | Feature graphic generator | `https://apppage.net/tools/feature-graphic-generator?q=com.example.app` |
| Icon sets for Android, iOS and web | App icon generator | `https://apppage.net/tools/app-icon-generator` |
| One link that opens the right store, plus QR code | Smart app link | `https://apppage.net/tools/smart-app-link` |
| Campaign links with UTM / App Store campaign tokens | Campaign URL builder | `https://apppage.net/tools/app-campaign-url-builder` |
| Universal Links / App Links files | App Links validator | `https://apppage.net/tools/app-links-validator?site=example.com` |

The app-ads.txt check also runs from a terminal or CI:
`npx app-ads-txt-validator example.com --pub pub-0000000000000000`
([apppage-net/app-ads-txt-validator](https://github.com/apppage-net/app-ads-txt-validator)).
