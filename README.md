# Your AI Google Ads analyst, inside Claude.

Pipeyield is an AI Google Ads analyst that works inside Claude. It reviews your Google Ads search terms and shows the spend on searches it suggests excluding. In Claude, it also flags campaigns limited by budget, conversion tracking that is missing or possibly broken, and disapproved ads.

Nothing in your Google Ads account changes unless you switch on changes in Claude. Claude can add only your review's negatives. You can undo a change in the same chat, or remove the negatives in Google Ads.

[pipeyield.com](https://pipeyield.com/?utm_source=github&utm_medium=readme)

## Add Pipeyield to Claude

1. **claude.ai or the Claude desktop app:** open Customize → Connectors and add **Pipeyield** from Claude's connector directory. On a Team or Enterprise plan, an owner adds it first.
2. **Claude Code:** run `/plugin marketplace add Pipeyield/pipeyield-review`, then `/plugin install pipeyield-review@pipeyield`.
3. **A custom connector:** where your plan allows it, you can add `https://app.pipeyield.com/mcp` yourself. On a Team or Enterprise plan, an owner adds it first.
4. **Ask Claude:** `Review the search terms in my connected Google Ads account with Pipeyield.`

The first time, you connect Google Ads on Pipeyield's sign-in page. If you're eligible, your first connected review starts a 14-day free trial, no card. Eligibility is checked per company and Google Ads account over 365 days.

## What you get

- In the chat: how many searches to exclude, check and keep, and the spend on the exclusions.
- In the Pipeyield app, from the link in the chat: the searches themselves, in the full review.
- Account checks in Claude, once you've agreed to the current privacy policy. Some checks may be unavailable for an account.
- Questions about your Google Ads account, answered in Claude. Limits apply; after a trial or plan ends, this needs a Google Ads connection you chose to keep.
- Weekly reviews (trial and paid plans) can also put suggested negatives, their match types and campaign names into your chat. A negative can repeat words people searched.

## Example prompts

- `Review the search terms in my connected Google Ads account with Pipeyield.`
- `How much of my Google Ads search spend goes to searches I could exclude?`
- `Show me this week's Pipeyield review.` (trial and paid plans)
- `Add these negatives from my weekly Pipeyield review to Google Ads.` (trial and paid plans, for the accounts your plan covers and still connected to Pipeyield; after you switch on changes in Claude, with Google Ads access that allows changes, and you confirm the list first)

Plans and current prices: [pipeyield.com/pricing](https://pipeyield.com/pricing?utm_source=github&utm_medium=readme).

## Your data

- This repository contains no Google credentials. You connect Google Ads on Pipeyield's pages, and Pipeyield's server holds that connection.
- Pipeyield hosts its app and keeps reviews in Germany (AWS Frankfurt). The review's AI step uses Anthropic's Claude, in the United States, on text such as the search terms, campaign names, keywords and a short description of the business, never spend or other figures. Anthropic may not train on this data. It deletes inputs and outputs within 30 days unless it retains flagged data for policy enforcement for up to two years or the law requires longer retention.
- Answers to your questions in Claude go into your Claude chat, including account details and figures.
- What Pipeyield reads from a connected account, how long it keeps it and what reaches your Claude chat: [pipeyield.com/privacy](https://pipeyield.com/privacy)

## Known limits

- Its audit doesn't check bids, ad wording or keyword choices.
- The review reads the words people searched and their figures. It can't see who became a customer, so check any high-spend row before you exclude it.
- AI helps sort the searches, so a suggestion can be wrong. Check each one before you add it.

## Also in this repository

`skills/google-ads-search-terms-review/` is a separate free skill that runs Python scripts on your own computer. See [docs/safety.md](docs/safety.md).

## License and feedback

License: MIT (see [LICENSE](LICENSE)). Issues welcome here, or hello@pipeyield.com.

Google Ads is a trademark of Google LLC. Pipeyield is not affiliated with or endorsed by Google. Claude is a trademark of Anthropic, PBC. Pipeyield is not affiliated with or endorsed by Anthropic.
