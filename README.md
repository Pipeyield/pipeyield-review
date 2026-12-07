# Your AI Google Ads analyst, inside Claude.

Pipeyield is an AI Google Ads analyst that works inside Claude. It reviews reported search terms that matched your keywords and shows the spend on searches it suggests excluding.

**[Add Pipeyield to Claude](https://pipeyield.com/claude?utm_source=github&utm_medium=readme)**

```mermaid
flowchart LR
  A[Reported search terms that matched your keywords] --> B[Pipeyield review] --> C[Exclude, check or keep] --> D[You decide what to add]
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
How much did I spend on the reviewed searches you suggest excluding?
```

Result for our sample account (made-up data, Nov 1 – Nov 30, 2026):

| | |
|---|---|
| Spend on searches suggested for exclusion | $1,464 |
| Search terms suggested for exclusion | 5 |
| Examples from the full review in Pipeyield | `free hris system`, `hr manager jobs` |

For the keyword-matched searches it reviews, Claude shows how many to exclude, check, and keep, plus the spend on suggested exclusions. Follow the link to Pipeyield to see the individual reviewed searches.

Where available, Claude shows counts of campaigns limited by budget and disapproved ads, and flags missing or possibly broken conversion tracking.

Pipeyield's Claude skill has no steps for adding or removing negative keywords. Add the ones you choose in Google Ads. You can undo eligible past Pipeyield changes in the Pipeyield app.

## Add Pipeyield to Claude

1. **claude.ai or the Claude desktop app:** open Plugins (or Customize → Connectors) and add **Pipeyield** from Claude's connector directory. On a Team or Enterprise plan, an organization owner enables it first.
2. **Claude Code:** run `/plugin marketplace add Pipeyield/pipeyield-review`, then `/plugin install pipeyield@pipeyield`.
3. **A custom connector:** where your plan allows it, you can add `https://app.pipeyield.com/mcp` yourself. On a Team or Enterprise plan, your organization adds it first.
4. **Ask Claude:** `Use Pipeyield to review reported search terms that matched my keywords in my connected Google Ads account.`

The first time, you connect Google Ads on Pipeyield's sign-in page. If you're eligible, your first connected review starts a 14-day free trial, no card. Eligibility is checked per company and Google Ads account over 365 days.

## How an AI assistant installs this

- **In Claude Code (2.1.275 or later):** run `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`. The person confirms the marketplace and scope if asked; run `/reload-plugins` if the plugin stays pending (add `--force` if it says to). Installing the plugin does not start a review or a trial.
- **On claude.ai or the Claude desktop app:** the person opens Plugins (or Customize → Connectors) and adds Pipeyield from the connector directory. On a Team or Enterprise plan, an organization owner enables it first.
- **Remote MCP server:** `https://app.pipeyield.com/mcp` (Streamable HTTP, sign-in with OAuth). Its sign-in is made for Claude and Claude Code, the supported clients.
- **Before starting a connected review, on every client** (showing a saved weekly review starts none): get the account's customer ID from `list_accounts`, name the account and its ID, and explain what the first review can start. Weekly reviews can start after the first review if the person agreed to them when connecting. They run while a trial or paid plan is active and can be stopped. For an eligible person with no Pipeyield trial or paid plan, the first review starts a 14-day trial with no card. Wait for their yes. A yes already given in the same chat for the same account is enough. Pass that ID on every call that starts or retries a review.
- **What stays with the person:** signing in, connecting Google Ads and agreeing to terms.

## What you get

- In the chat: how many searches to exclude, check and keep, and the spend on the exclusions.
- In the Pipeyield app, from the link in the chat: the searches themselves, in the full review.
- Account checks in Claude, once you've agreed to the current privacy policy. Some checks may be unavailable for an account.
- Where available, Claude can answer questions about your connected Google Ads account after you agree to the current privacy policy. Limits apply. After a trial or paid plan ends, this requires a Google Ads connection you chose to keep.
- On trial and paid plans, Claude can show the latest saved weekly review summary and give you a link to open the review or reviews in Pipeyield.

## Example prompts

- `Use Pipeyield to review reported search terms that matched my keywords in my connected Google Ads account.`
- `How much did I spend on the reviewed searches you suggest excluding?`
- `Show me this week's Pipeyield review.` (trial and paid plans)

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
