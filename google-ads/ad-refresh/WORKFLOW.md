# Ad refresh: new ads from what converts

Write new responsive search ads from the search terms that converted, review the current ads, and give paste-ready new ads with a test plan. It works from the connected account or pasted ad text and search terms. The new ad is added paused, by hand in Google Ads. It changes nothing.

## Inputs
Optional: account, campaign or ad group, words to avoid. Or the current ad text and converting search terms pasted into the chat.

## Steps
1. [connection.md](../shared/connection.md), then pick the account, or take the pasted text.
2. Read the ads ([tools.md](../shared/tools.md)): per ad group, the current responsive search ads, their headlines and descriptions, pins, ad strength, approval status, clicks and conversions.
3. Read the search terms for the last 90 days: converting phrases first, by conversions.
4. Note what's weak in the current ads: converting phrases missing from headlines, repeated headlines, fewer than 11 distinct headlines, policy topics on ads not fully approved.
5. Write one new ad per ad group (or one for the campaign when no ad groups are named, and say so) under the ad-copy rules ([ad-text-rules.md](../shared/ad-text-rules.md)): at least 3 headlines built from converting phrases, character counts, a policy pass. Use only facts the business gave you.
6. Write the test plan ([money-rules.md](../shared/money-rules.md) §7): the new ad runs next to the old; no decision before 100 clicks, 1,000 impressions and 7 days per ad.
7. Give the steps to add the ad paused in Google Ads, and the step to turn it on later, separately.
8. Read back with the ads read when the person says it's added.

## Rules
- Never pause or remove the current ad in the same step.
- Ad strength is a hint about variety, not a result; never pause an ad on strength alone.
- Conversion decisions only at 15 conversions per ad.
- This step changes nothing. Say so in the closing line.

## Output
1. Per ad group: current ads (strength, approval, clicks, conversions) and what's weak.
2. The language bank: the converting search phrases, by conversions.
3. One new ad per ad group (or per campaign when no ad groups are named), with character counts and a policy pass.
4. The steps to add it paused, and the test plan with the judge-by date.

## Worked example

Ad group "Emergency" (Riverside Plumbing, open 24 hours). Converting terms (90 days): "emergency plumber near me" 9, "24 hour plumber" 6, "burst pipe repair" 4. Current ad: strength "Poor", 4 headlines, none mention 24 hours.
New headlines from the bank: "24 Hour Emergency Plumber" (25), "Burst Pipe Repair" (17), "Emergency Plumber Near You" (26). Steps in Google Ads: Ads → plus button → Responsive search ad → enter the web address, headlines and descriptions → Save, then set the new ad to Paused straight away. Turning it on is a separate step, once you've read it through. Judge it only after the test plan's 100 clicks.

## Sources

- [Google Ads Help: About responsive search ads](https://support.google.com/google-ads/answer/7684791)
- [Google Ads API: responsive search ads overview](https://developers.google.com/google-ads/api/docs/responsive-search-ads/overview)
- [Google Ads policy: Editorial](https://support.google.com/adspolicy/answer/6021546)
- [Google Ads policy: Punctuation and symbols](https://support.google.com/adspolicy/answer/14847994)
- [Google Ads policy: Capitalization](https://support.google.com/adspolicy/answer/14848295)
- [Google Ads policy: Phone number in ad text](https://support.google.com/adspolicy/answer/14848200)
- [Google Ads API: create responsive search ads](https://developers.google.com/google-ads/api/docs/responsive-search-ads/create-responsive-search-ads)
- [Optmyzr: RSA performance study](https://www.optmyzr.com/blog/google-rsa-performance-study/)
- [Search Engine Journal: ad strength vs results](https://www.searchenginejournal.com/google-favors-high-ad-strength-rsas-but-lower-rated-ads-convert-better/595478/)
- [Adalysis: ad testing thresholds](https://docs.adalysis.com/tools/ad-testing/faqs/ad-testing-thresholds)
