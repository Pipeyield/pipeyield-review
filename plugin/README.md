# Google Ads Audit & PPC Agent by Pipeyield

Your AI agent for Google Ads, in Claude. Ask about your account in plain words: spend, campaigns, keywords, search terms, ads, budget pacing and recent changes.

Pipeyield's search-terms review finds searches that look wasted and the negative keywords to add. The full list opens in the Pipeyield app. You can add negative keywords and pause keywords with Pipeyield from Claude, and undo them (limits in our Terms); these changes aren't offered in Claude Code. Nothing in your Google Ads account changes until you confirm it.

Made for anyone who runs Google Ads search campaigns: business owners, in-house marketers, freelancers and agencies.

Free to start, no card. Plans: pipeyield.com/pricing

## Install

In Claude Code (2.1.275 or later): `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`

The first time, you sign in and connect Google Ads on Pipeyield's page. Your first Google Ads lookup or review can start a free trial, no card; there is one trial per Pipeyield login and per Google Ads account.

To look first without Google Ads, press "Use the demo account (sample data)" on the sign-in page: it shows a search-terms review on made-up data.

## Example prompts

- `What did I spend last month, and what did each conversion cost?`
- `Which searches cost the most last month without a conversion?`
- `Where is my Google Ads account wasting money?`
- `Add negative keywords from my Pipeyield review.` (in Claude, not Claude Code)
- `Which keywords spent the most last month without a conversion? Pause the ones I pick.` (in Claude, not Claude Code)

## Skills

- `google-ads-analyst`: getting started. What Pipeyield can do in the chat, connecting Google Ads, choosing an account, and questions about your plan.
- `google-ads-audit`: a check of the whole account: what to fix first, and the next step for each fix. On the free plan, reviews run on Pipeyield's website.
- `negative-keywords`: the negative keywords from a Pipeyield search terms review. In Claude Code it gives the counts and a link to the full list.
- `wasted-spend`: spend on searches that don't fit your business, and keywords that cost too much for what they bring.
- `search-terms`: the searches people typed before clicking, with their spend, clicks and conversions, for a period or a campaign you name.
- `performance-report`: how your campaigns did compared with the days before, in spend, clicks and conversions.
- `budget-pacing`: whether this month's spend is on pace, and where the month would end at this rate.
- `change-history`: recent changes in the account, from Google's change history of the last 28 days.

For every other question about your account, and for changes, Claude uses Pipeyield's tools directly. They can prepare changes in Claude (not Claude Code), and undo them. Nothing in your Google Ads account changes until you confirm it. Typing yes in the chat doesn't confirm a change.

## What it runs and sends

This plugin holds eight skills and the address of Pipeyield's connector (`https://app.pipeyield.com/mcp`). It contains no scripts and reads no credentials or files from your computer.

When Claude uses a Pipeyield tool, it sends the connector what that tool needs, such as the account you picked and the review's reference. Pipeyield's server reads your connected Google Ads account to answer and to make the review. Results and answers go into your Claude chat, and can include figures, search terms, keywords, campaign and account names and IDs. Some results include a line promoting Pipeyield's paid plans. What it reads, how long it keeps it and what reaches your chat: [privacy notice](https://pipeyield.com/privacy).

## Known limits

- In Claude, reviews in the trial and on a paid plan include account checks, once you've agreed to the current privacy policy; some may be unavailable for an account.
- The review's audit doesn't check bids, ad wording or keyword choices.
- The review reads reported search terms that matched your keywords and their figures. It can't see who became a customer, and AI helps sort the searches, so check each suggestion before you add it.

## Troubleshooting

- **Claude asks you to sign in or connect Google Ads:** finish that on Pipeyield's page, then ask again.
- **You have several Google Ads accounts:** ask which accounts Pipeyield can use, then name one.
- **The review is not ready:** ask again in a little while.
- **Anything else:** email hello@pipeyield.com or open a [GitHub issue](https://github.com/Pipeyield/pipeyield-review/issues).

Pipeyield is not affiliated with or endorsed by Google. Google Ads is a trademark of Google LLC.

[pipeyield.com](https://pipeyield.com/) · [Privacy](https://pipeyield.com/privacy) · [Terms](https://pipeyield.com/terms)
