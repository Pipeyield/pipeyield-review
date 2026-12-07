# Your AI Google Ads analyst, inside Claude.

Pipeyield is an AI Google Ads analyst that works inside Claude. It reviews your Google Ads search terms and shows the spend on searches it suggests excluding.

**[Add Pipeyield to Claude](https://pipeyield.com/claude?utm_source=github&utm_medium=readme)**

```mermaid
flowchart LR
  A[Your Google Ads search terms] --> B[Pipeyield review] --> C[Exclude, check or keep] --> D[You decide what to add]
```

## Install in Claude Code

Run these in a Claude Code session. Using claude.ai or the desktop app? See [Add Pipeyield to Claude](#add-pipeyield-to-claude).

```
/plugin marketplace add Pipeyield/pipeyield-review
/plugin install pipeyield@pipeyield
```

If your Claude Code is 2.1.275 or later, one line also works: `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`. Then run `/pipeyield:google-ads-analyst review my connected account`. If asked, confirm the marketplace and choose an installation scope. If the plugin stays pending, run `/reload-plugins` (add `--force` if it says to). If asked, follow the link to sign in to Pipeyield and connect Google Ads. If Claude Code says `plugin:pipeyield:pipeyield` needs you to sign in again, run `/mcp` to re-authenticate.

## One example

Ask:

```
How much of my Google Ads search spend goes to searches you suggest excluding?
```

Result for our sample account (made-up data, Nov 1 – Nov 30, 2026):

| | |
|---|---|
| Spend on searches suggested for exclusion | $1,464 |
| Search terms suggested for exclusion | 5 |
| Examples | `free hris system`, `hr manager jobs` |

For the keyword-matched searches it reviews, Claude shows how many to exclude, check, and keep, plus the spend on suggested exclusions. The link opens the individual reviewed searches in Pipeyield. Weekly reviews can also show suggested negative keywords in the chat.

In Claude, where available, it also flags campaigns limited by budget, conversion tracking that is missing or possibly broken, and disapproved ads.

Nothing in your Google Ads account changes unless you switch on changes in Claude. Claude can add only the negatives from your weekly review, after you switch on changes and confirm the list. You can undo a change in the same chat, or remove the negatives in Google Ads.

## Add Pipeyield to Claude

1. **claude.ai or the Claude desktop app:** open Customize → Connectors and add **Pipeyield** from Claude's connector directory. On a Team or Enterprise plan, an owner adds it first.
2. **Claude Code:** run `/plugin marketplace add Pipeyield/pipeyield-review`, then `/plugin install pipeyield@pipeyield`.
3. **A custom connector:** where your plan allows it, you can add `https://app.pipeyield.com/mcp` yourself. On a Team or Enterprise plan, an owner adds it first.
4. **Ask Claude:** `Review the search terms in my connected Google Ads account with Pipeyield.`

The first time, you connect Google Ads on Pipeyield's sign-in page. If you're eligible, your first connected review starts a 14-day free trial, no card. Eligibility is checked per company and Google Ads account over 365 days.

## How an AI assistant installs this

- **In Claude Code (2.1.275 or later):** run `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`. The person confirms the marketplace and scope if asked; run `/reload-plugins` if the plugin stays pending (add `--force` if it says to). Installing the plugin does not start a review or a trial.
- **On claude.ai or the Claude desktop app:** the person adds it: Customize → Connectors, then Pipeyield from the connector directory. On a Team or Enterprise plan, an owner adds it first.
- **Remote MCP server:** `https://app.pipeyield.com/mcp` (Streamable HTTP, sign-in with OAuth). Its sign-in is made for Claude and Claude Code, the supported clients.
- **Before starting a connected review, on every client** (showing a saved weekly review starts none): get the account's customer ID from `list_accounts`, name the account and its ID, say that an account's first eligible connected review sets it up for weekly reviews while a trial or plan is active (they can be stopped) and, for someone with no Pipeyield trial or plan yet, starts a 14-day trial with no card, and wait for their yes. A yes already given in the same chat for the same account is enough. Pass that ID on every call that starts or retries a review.
- **Before adding negatives:** show the account name and customer ID from the weekly review, and the preview's campaigns, exact negatives and match types. **Before undoing:** show the account and what the preview says would be removed, with any warning. Send a confirmation code only after their yes.
- **What stays with the person:** signing in, connecting Google Ads and agreeing to terms.

## What you get

- In the chat: how many searches to exclude, check and keep, and the spend on the exclusions.
- In the Pipeyield app, from the link in the chat: the searches themselves, in the full review.
- Account checks in Claude, once you've agreed to the current privacy policy. Some checks may be unavailable for an account.
- Questions about your Google Ads account, answered in Claude. Limits apply; after a trial or plan ends, this needs a Google Ads connection you chose to keep.
- Weekly reviews (trial and paid plans) can also put suggested negatives, their match types and campaign names into your chat. A negative can repeat words people searched.

## Example prompts

- `Review the search terms in my connected Google Ads account with Pipeyield.`
- `How much of my Google Ads search spend goes to searches you suggest excluding?`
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

## Safety

See [docs/safety.md](docs/safety.md).

## License and feedback

License: MIT (see [LICENSE](LICENSE)). Issues welcome here, or hello@pipeyield.com.

Google Ads is a trademark of Google LLC. Pipeyield is not affiliated with or endorsed by Google. Claude is a trademark of Anthropic, PBC. Pipeyield is not affiliated with or endorsed by Anthropic.
