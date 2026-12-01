# Your AI Google Ads analyst, inside Claude.

Pipeyield is an AI Google Ads analyst that works inside Claude. It reviews your Google Ads search terms and shows the spend on searches it suggests excluding.

**See your estimated monthly spend on Google Ads searches you could exclude. Free, no card.** [pipeyield.com](https://pipeyield.com/?utm_source=github&utm_medium=readme)

Every search it suggests excluding comes with a reason, so you can check each one against what you know.

Nothing in your Google Ads account changes unless you switch on changes in Claude. Claude can add only your review's negatives. You can undo a change in the same chat, or remove the negatives in Google Ads. Before you switch changes on, read [Changes in your Google Ads account](#changes-in-your-google-ads-account).

If this helps, a star helps others find it.

## Add Pipeyield to Claude

1. **claude.ai or the Claude desktop app:** open Customize → Connectors and add **Pipeyield** from Claude's connector directory. On a Team or Enterprise plan, an owner adds it first.
2. **Claude Code:** run `/plugin marketplace add Pipeyield/pipeyield-review`, then `/plugin install pipeyield-review@pipeyield`.
3. **Ask Claude:** `Review my Google Ads search terms with Pipeyield.` Claude gives you a link to upload your search terms export, no Pipeyield account needed. You can also connect your Google Ads account instead.

More ways to run it, including a custom connector URL, are under [Ways to run it](#ways-to-run-it).

> Example below: our sample review of a made-up HR and payroll software account that sells in the United States.

**Input:** four of the 232 searches in the [sample search terms file](https://pipeyield.com/examples/search-terms-sample.csv) (one month, in US dollars; other columns left out):

```
Search term,Keyword,Cost,Conversions
payroll funding company,online payroll service,211.26,0.00
payroll direct deposit not received,online payroll service,142.46,0.00
payroll software uk,online payroll service,133.07,0.00
payroll specialist jobs,online payroll service,32.16,0.00
```

**Result** (monthly averages for spend):

```
About $2,050 a month goes to 70 searches you can exclude:
people after a different product, job seekers and people
looking for another company.
279 clicks, 0 conversions · 17% of this file's search spend
63 negatives cover all 70 searches.

[payroll funding company]              exact                       $207 a month
[payroll direct deposit not received]  exact                       $140 a month
[payroll software uk]                  exact                       $131 a month
"jobs"                                 phrase  covers 5 searches   $126 a month

None of these block your 15 keywords or 134 buyer searches.
```

## What you need
For an upload review, one export from Google Ads: **Campaigns → Insights and reports → Search terms**, the last 90 days, downloaded as CSV (Excel works too). Include the Cost column, and add the Keyword column so negatives are also checked against the bid keywords in the export. Conversions help, but aren't required. Tip: fill in "Where does this business sell?" on the upload page Claude links to. Searches from places it doesn't sell to can then be excluded. No export to hand? Download the [sample search terms file](https://pipeyield.com/examples/search-terms-sample.csv), a made-up account, and ask Claude to review it.

## Ways to run it
1. **In Claude Code, with this plugin** (2.1.275 or later): run `/plugin install pipeyield-review --marketplace Pipeyield/pipeyield-review`, or `/plugin marketplace add Pipeyield/pipeyield-review` and then `/plugin install pipeyield-review@pipeyield`.
2. **On claude.ai or the Claude desktop app, as a connector:** add Pipeyield from Claude's connector directory. Or, where your plan allows custom connectors, open Customize → Connectors, choose "+ Add", then "Add custom connector", name it `Pipeyield` and enter `https://app.pipeyield.com/mcp`. On Team and Enterprise plans, an owner adds a custom connector first.

In Claude you can review in two ways:
- **Upload an export (no sign-in).** Ask Claude to review a search terms report. It gives you an upload link that works for 24 hours. Upload the export on Pipeyield's page, and the result shows in the chat. Pipeyield reads the cost figures from the file and calculates the totals. The result may end with one line about Pipeyield's paid weekly plan.
- **Connect your Google Ads account.** Sign in to Pipeyield when Claude asks, and connect Google Ads on Pipeyield's pages. Your first audit starts a 14-day free trial, no card. Trial eligibility is checked per company and per Google Ads account over 365 days.

For local setup, open the [skill folder](skills/google-ads-search-terms-review/).

## Review an export locally
An assistant with Python 3.10 or later can use `skills/google-ads-search-terms-review/`, a free skill, to review a supported Google Ads search terms export. It needs no account with us and doesn't connect to your Google Ads account. Its bundled Python scripts use only the standard library. They calculate totals when the export supports them and check proposed negatives against protected searches and the keywords supplied. If your assistant sends export data to a provider, check that provider's data terms. Check every negative before you add it. This skill was moved here from Pipeyield/google-ads-search-terms-review. More in [docs/safety.md](docs/safety.md).

## Example prompts

1. **`Review my Google Ads search terms report with Pipeyield. I'll upload it.`**
   Claude gives you a link. Upload your report on that page (the file never goes through the chat), then tell Claude "It's uploaded", and it shows you the review: about how much goes to searches you can exclude, the negatives to paste, and up to three examples each of buyer searches to keep and searches to check by hand. When the review finds nothing to exclude, Claude says so.

2. **`It's uploaded. Just give me the negatives to paste.`**
   Claude fetches a shorter version of your review, with the spend headline and any negatives ready to paste into Google Ads. It leaves out the explanations of the individual suggestions.

3. **`Which of these should I check before adding them, and why?`**
   The standard chat result for an upload gives the spend on possible exclusions, lists the negatives to paste and explains up to five suggestions. The spend is a monthly figure, except for a file covering under 14 days, where it is for the days in the file. The review page explains every suggested exclusion.

4. **`Where is my Google Ads search spend wasted?`**
   For a connected account during a trial or on a paid plan. Claude asks you to sign in to Pipeyield the first time, then starts the review and shows how many searches to exclude, check and keep and, when it suggests exclusions, a spend figure for them, with a link to the full review in Pipeyield. The answer can also include audit counts and statuses.

Tip: if the business only sells in some places, fill in "Where does this business sell?" on the upload page, so searches from other places can be excluded.

## What you get on the review page
- **The number:** about how much goes to searches you can exclude, with the clicks and conversions they got in your report.
- **Root negatives for the usual unwanted words:** when a job, course or piracy word (like `jobs`, `course` or `crack`) is in 2 or more of the searches to exclude, it can become one phrase-match negative, if it passes the conflict check (`"jobs"` covers 5 searches in the example). Other suggested negatives are exact match.
- **A reason for every suggested exclusion,** in plain words: `Wants payroll financing, not payroll software.` When a phrase negative covers several searches, the reason quotes its word: `Looking for a job, not a supplier ("jobs").`
- **A conflict check:** negatives are checked against the buyer searches in your report and, when it has the Keyword column, the bid keywords in it. If a phrase negative conflicts, the review can suggest exact negatives instead. A suggested exclusion that matches a bid keyword is held for you to check by hand.
- **Buyers to keep:** searches that look like your buyers. We never suggest excluding them.
- **Check by hand:** searches held back by the conversion, brand or bid-keyword checks, and searches the words alone can't decide. An explicit job search that names your brand can still be suggested as an exact negative. If your export keeps Google's Added/Excluded column, the review leaves out what you've already excluded and never puts what you've added as a keyword in exclude.
- **The download:** a CSV file, or copy the list and paste it into a negative keyword list (Tools → Shared library → Exclusion lists → Negative keyword lists). Filter by campaign when the file has several.
- **A business profile you can correct:** what the account sells and where it sells, and the review re-runs with your correction.

## Changes in your Google Ads account
### Adding negatives
Having Pipeyield add negatives for you requires a connected Google Ads account on a trial or paid plan. In Claude, you choose them from that account's weekly review. This plugin tells Claude to show each negative with its campaign and ask for your yes before adding or removing it.

### Before you approve any change
If you use the connector without this plugin, ask Claude to check the account name and customer ID against the change record before it previews Undo. For any change, ask Claude to show the account and every negative with its campaign, then wait for your yes. Pipeyield's server acts when Claude sends the confirmed request, and it can't see whether you said yes in the chat. Check that preview before you approve a change.

### Undo
When an attempt to add negatives succeeds, or its result is unclear, save the change ID, if you got one, with the name and customer ID of the Google Ads account. To undo in Claude, you need access to Pipeyield from Claude and that Google Ads account still connected to Pipeyield. Switch on changes in Claude if asked.

This plugin uses the 20 newest change records to find the one you mean. It doesn't preview Undo for an earlier-chat change outside them from a saved ID, because the preview doesn't name the account: email hello@pipeyield.com, or check Google Ads change history and remove the negatives there. If Claude can't undo a change, find those negatives in Google Ads change history and remove them there. If your trial or paid plan stays ended, Pipeyield deletes its change records in its 30-day cleanup; after that, find those negatives in Google Ads change history and remove them there.

For a change from an earlier chat, or one with an unclear result, check in Google Ads change history that each negative still in a previewed campaign is the original one that change added, before you approve Undo. If you can't check that, handle the removal in Google Ads.

## Known limits
- The search terms review reads the words people searched and their figures. It can't see who became a customer, so check any high-spend row before you exclude it.
- AI helps sort the searches, so a suggestion can be wrong. Check each one before you add it.
- In Claude, the standard result for an uploaded report explains up to five suggestions. The review page explains every suggested exclusion.
- Pipeyield's server can't see whether you said yes in the chat. Check each change preview before you approve it.

## Your data
- This repository includes the plugin and a local review skill. They contain no Google credentials. If you connect Google Ads, you do it on Pipeyield's pages, and Pipeyield's server holds that connection.
- An uploaded file goes to our server over HTTPS and is reviewed there. For a free upload review, the file and its review normally expire within 24 hours, or within 7 days if you ask us to email the review. Automatic cleanup then deletes them. If you ask for the review by email, Pipeyield also keeps a send record with your email address for 7 days from the request. For reviews kept in your Pipeyield account, see the [privacy notice](https://pipeyield.com/privacy).
- Pipeyield hosts its app and keeps uploaded files and reviews in Germany (AWS Frankfurt). The review's AI step uses Anthropic's Claude, in the United States, on text such as the search terms, campaign names, keywords and a short description of the business, never spend or other figures. Anthropic may not train on this data. It deletes inputs and outputs within 30 days unless it retains flagged data for policy enforcement for up to two years or the law requires longer retention.
- What Pipeyield reads from a connected account, how long it keeps it and what reaches your Claude chat: [pipeyield.com/privacy](https://pipeyield.com/privacy)
- Only upload data you're allowed to share. Search terms can contain names typed by searchers.

## Weekly reviews and plans
Free uploads generally allow one review per Google Ads account per month, with up to 10 free reviews per network per month. A report whose campaign names are all generic, such as "Campaign 1", is counted by your network and those names instead of by account. Paid plans review connected accounts every week. Instead of connecting, you can add a scheduled Google Ads script or upload a file each week. Weekly reviews can include undecided searches again. An excluded search can return if it spends again. A kept search can return if its spend rises by more than 50% or it records new conversions.

- **One account:** $79 a month.
- **Up to 10 accounts:** $149 a month.

Tax included. Cancel anytime. During your 14-day trial, you can choose one Google Ads account to keep connected for one free review a month in Pipeyield after the trial ends. Uploads and connected checks share that allowance when Pipeyield can match the upload to the account. Pipeyield disconnects the account after 180 days without a free review. More than 10 accounts? Email hello@pipeyield.com. Current plans: [pipeyield.com/pricing](https://pipeyield.com/pricing?utm_source=github&utm_medium=readme)

## Links
- [Connect Claude to Google Ads: your options, compared](https://pipeyield.com/guides/connect-claude-to-google-ads?utm_source=github&utm_medium=readme)
- [Google Ads search term guides](https://pipeyield.com/guides?utm_source=github&utm_medium=readme)
- [Free search terms skill](skills/google-ads-search-terms-review/)
- [Plans and pricing](https://pipeyield.com/pricing?utm_source=github&utm_medium=readme)
- [Issues](https://github.com/Pipeyield/pipeyield-review/issues)

## License and feedback
License: MIT (see [LICENSE](LICENSE)). Issues welcome here, or hello@pipeyield.com.

Google Ads is a trademark of Google LLC. Pipeyield is not affiliated with or endorsed by Google. Claude is a trademark of Anthropic, PBC. Pipeyield is not affiliated with or endorsed by Anthropic.
