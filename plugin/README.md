# Pipeyield

**Your AI Google Ads analyst, inside Claude.**

Pipeyield is an AI Google Ads analyst that works inside Claude. It reviews your Google Ads search terms and shows the spend on searches it suggests excluding. In Claude, it also flags campaigns limited by budget, conversion tracking that is missing or possibly broken, and disapproved ads.

Nothing in your Google Ads account changes unless you switch on changes in Claude. Claude can add only your review's negatives. You can undo a change in the same chat, or remove the negatives in Google Ads.

Undo in Claude works while you're still signed in to Pipeyield, the account is connected, changes are still switched on, your Google Ads access still allows removing negatives and Pipeyield has the change record.

## Install

In Claude Code (2.1.275 or later): `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`

The first time, you connect Google Ads on Pipeyield's sign-in page. An eligible first connected review starts a 14-day trial, no card; weekly reviews run during it if you agreed to them when connecting; there is one trial per company and Google Ads account.

To try it without Google Ads, press "Use the demo account (sample data)" on the sign-in page. It holds two sample accounts of made-up data, and nothing is changed in Google Ads.

## Example prompts

- `Review the search terms in my connected Google Ads account with Pipeyield.`
- `How much of my Google Ads search spend goes to searches I could exclude?`
- `Which Google Ads accounts can Pipeyield review?`
- `Show me this week's Pipeyield review.` (trial and paid plans)
- `Add these negatives from my weekly Pipeyield review to Google Ads.` (trial and paid plans, for the accounts your plan covers; after you switch on changes in Claude, with Google Ads access that allows changes, and you confirm the list first)

## What it runs and sends

This plugin holds one skill and the address of Pipeyield's connector (`https://app.pipeyield.com/mcp`). It contains no scripts and reads no credentials or files from your computer.

When Claude uses a Pipeyield tool, it sends the connector what that tool needs, such as the account you picked and the review's reference. Pipeyield's server reads your connected Google Ads account to make the review and the account checks. It adds negatives only after you switch on changes in Claude, and the skill has Claude show you the list and ask for your yes first. Results and answers go into your Claude chat, and can include figures, search terms, keywords, campaign and account names and IDs. To add negatives, Claude sends the review's ID, the negatives you picked and then a confirmation code; to undo, the change's ID and then a confirmation code. What it reads, how long it keeps it and what reaches your chat: [privacy notice](https://pipeyield.com/privacy).

## Known limits

- Account checks appear once you've agreed to the current privacy policy; some may be unavailable for an account.
- Its audit doesn't check bids, ad wording or keyword choices.
- The review reads the words people searched and their figures. It can't see who became a customer, and AI helps sort the searches, so check each suggestion before you add it.

## Troubleshooting

- **Claude asks you to sign in or connect Google Ads:** finish that on Pipeyield's page, then ask again.
- **You have several Google Ads accounts:** ask which accounts Pipeyield can review, then name one.
- **The review is not ready:** ask again in a little while.
- **Anything else:** email hello@pipeyield.com or open a [GitHub issue](https://github.com/Pipeyield/pipeyield-review/issues).

[pipeyield.com](https://pipeyield.com/) · [Privacy](https://pipeyield.com/privacy) · [Terms](https://pipeyield.com/terms)
