# Pipeyield

**Your AI Google Ads analyst, inside Claude.**

Pipeyield is an AI Google Ads analyst that works inside Claude. It reviews reported search terms that matched your keywords and shows the spend on searches it suggests excluding. Where available, Claude shows counts of campaigns limited by budget and disapproved ads, and flags missing or possibly broken conversion tracking.

This plugin's skill has no steps for adding or removing negative keywords. Add the ones you choose in Google Ads. You can undo eligible past Pipeyield changes in the Pipeyield app.

## Install

In Claude Code (2.1.275 or later): `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`

The first time, you connect Google Ads on Pipeyield's sign-in page. An eligible first connected review starts a 14-day trial, no card; weekly reviews run during it if you agreed to them when connecting; there is one trial per company and Google Ads account.

To try it without Google Ads, press "Use the demo account (sample data)" on the sign-in page. It holds two sample accounts of made-up data.

## Example prompts

- `Use Pipeyield to review reported search terms that matched my keywords in my connected Google Ads account.`
- `How much did I spend on the reviewed searches you suggest excluding?`
- `Which Google Ads accounts can Pipeyield review?`
- `Show me this week's Pipeyield review.` (trial and paid plans)

## What it runs and sends

This plugin holds one skill and the address of Pipeyield's connector (`https://app.pipeyield.com/mcp`). It contains no scripts and reads no credentials or files from your computer.

When Claude uses a Pipeyield tool, it sends the connector what that tool needs, such as the account you picked and the review's reference. Pipeyield's server reads your connected Google Ads account to make the review and the account checks. Results and answers go into your Claude chat, and can include figures, search terms, keywords, campaign and account names and IDs. What it reads, how long it keeps it and what reaches your chat: [privacy notice](https://pipeyield.com/privacy).

## Known limits

- Account checks appear once you've agreed to the current privacy policy; some may be unavailable for an account.
- Its audit doesn't check bids, ad wording or keyword choices.
- The review reads reported search terms that matched your keywords and their figures. It can't see who became a customer, and AI helps sort the searches, so check each suggestion before you add it.

## Troubleshooting

- **Claude asks you to sign in or connect Google Ads:** finish that on Pipeyield's page, then ask again.
- **You have several Google Ads accounts:** ask which accounts Pipeyield can review, then name one.
- **The review is not ready:** ask again in a little while.
- **Anything else:** email hello@pipeyield.com or open a [GitHub issue](https://github.com/Pipeyield/pipeyield-review/issues).

[pipeyield.com](https://pipeyield.com/) · [Privacy](https://pipeyield.com/privacy) · [Terms](https://pipeyield.com/terms)
