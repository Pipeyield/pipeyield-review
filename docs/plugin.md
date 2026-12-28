# Pipeyield plugin for Claude

**A quick Google Ads audit in Claude: add Pipeyield, connect Google Ads and ask "Where am I wasting ad spend?"**

Your AI agent for Google Ads, in Claude. Ask about your account in plain words: spend, campaigns, keywords, search terms, ads, budget pacing and recent changes.

Pipeyield's search-terms review finds searches that look wasted and the negative keywords to add. The full list opens in the Pipeyield app. You can add negative keywords and pause keywords with Pipeyield from Claude, and undo both (limits in our Terms); these changes aren't offered in Claude Code. Nothing in your Google Ads account changes until you confirm it.

**[Add Pipeyield to Claude](https://pipeyield.com/claude?utm_source=github&utm_medium=readme)**

```mermaid
flowchart LR
  A[Reported search terms that matched your keywords] --> B[Pipeyield review] --> C[Exclude, check or keep] --> D[You pick what to change] --> E[You confirm]
```

## Add Pipeyield to Claude

1. **claude.ai or the Claude desktop app:** open Plugins (or Customize → Connectors) and add **Pipeyield** from Claude's directory. On a Team or Enterprise plan, an organization owner enables it first.
2. **Claude Code (2.1.275 or later):** `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`
3. **Claude Code (older):** run `/plugin marketplace add Pipeyield/pipeyield-review`, then `/plugin install pipeyield@pipeyield`.
4. **A custom connector:** where your plan allows it, you can add `https://app.pipeyield.com/mcp` yourself.

In Claude Code, if the plugin stays pending, run `/reload-plugins` (add `--force` if it says to). If it says `plugin:pipeyield:pipeyield` needs you to sign in, run `/mcp`. The first time, you sign in and connect Google Ads on Pipeyield's page.

## Free trial and plans

A free trial can start with your first Google Ads lookup or review: no card, one trial per Pipeyield login and per Google Ads account. Then there's a free plan with monthly limits. Paid plans and current prices: [pipeyield.com/pricing](https://pipeyield.com/pricing?utm_source=github&utm_medium=readme). Some results include a line promoting Pipeyield's paid plans.

## One example

Ask:

```
How much did I spend on the reviewed searches you suggest excluding?
```

Result for our sample account (made-up data, 7 days scaled to a month):

| | |
|---|---|
| Monthly spend at this pace on searches suggested for exclusion | $1,464 |
| Search terms suggested for exclusion | 5 |
| Examples from the full review in Pipeyield | `free hris system`, `hr manager jobs` |

For the keyword-matched searches it reviews, Claude shows how many to exclude, check, and keep, plus the spend on suggested exclusions. Follow the link to Pipeyield to see the individual reviewed searches.

## Example prompts

- `What did I spend last month, and what did each conversion cost?`
- `Where is my Google Ads account wasting money?`
- `Which searches cost the most last month without a conversion?`
- `Which campaigns are limited by budget?`
- `Add negative keywords from my Pipeyield review.` (in Claude, not Claude Code)
- `Which keywords spent the most last month without a conversion? Pause the ones I pick.` (in Claude, not Claude Code)

## How an AI assistant installs this

- **In Claude Code (2.1.275 or later):** run `/plugin install pipeyield --marketplace Pipeyield/pipeyield-review`. Installing does not start a review or a trial.
- **On claude.ai or the Claude desktop app:** the person opens Plugins (or Customize → Connectors) and adds Pipeyield from the directory.
- **Remote MCP server:** `https://app.pipeyield.com/mcp` (Streamable HTTP, sign-in with OAuth). Its sign-in is made for Claude and Claude Code, the supported clients.
- **Before the first Google Ads lookup or review:** get the account's customer ID from `list_accounts` and call `get_plan`. If there is more than one account and the person named none, ask which one. If `get_plan` says the first lookup starts the free trial, say in one line that this answer can start it (no card; not if that Google Ads account has already had one), and give the answer in the same turn.
- **Changes:** a tool makes one only after the person confirms it. Typing yes in the chat doesn't confirm a change. See [docs/safety.md](safety.md).
- **What stays with the person:** signing in, connecting Google Ads and agreeing to terms.

## Your data

- This repository contains no Google credentials. You connect Google Ads on Pipeyield's pages, and Pipeyield's server holds that connection.
- Pipeyield hosts its app and keeps reviews in Germany (AWS Frankfurt). The review's AI step uses Anthropic's Claude, in the United States, on text such as the search terms, campaign names, keywords and a short description of the business, never spend or other figures. Anthropic may not train on this data. It deletes inputs and outputs within 30 days unless it retains flagged data for policy enforcement for up to two years or the law requires longer retention.
- Answers to your questions in Claude go into your Claude chat, including account details and figures.
- What Pipeyield reads from a connected account, how long it keeps it and what reaches your Claude chat: [pipeyield.com/privacy](https://pipeyield.com/privacy)

## Known limits

- In Claude, reviews in the trial and on a paid plan include account checks, once you've agreed to the current privacy policy; some may be unavailable for an account.
- The review's audit doesn't check bids, ad wording or keyword choices.
- The review reads reported search terms that matched your keywords and their figures. It can't see who became a customer, and AI helps sort the searches, so check each suggestion before you add it.

## Safety

See [docs/safety.md](safety.md).

## License and feedback

License: MIT (see [LICENSE](../LICENSE)). Issues welcome here, or hello@pipeyield.com.

Google Ads is a trademark of Google LLC. Pipeyield is not affiliated with or endorsed by Google. Claude is a trademark of Anthropic, PBC. Pipeyield is not affiliated with or endorsed by Anthropic.
