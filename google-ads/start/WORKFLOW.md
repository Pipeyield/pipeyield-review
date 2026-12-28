# Start: connect check and 30-day snapshot

The first step with a Google Ads account: confirm the connection, show a 30-day snapshot, and suggest what to ask next. It works from the connected account or from figures pasted into the chat. This step changes nothing.

## Inputs
None. Optional: which account; or the 30-day figures pasted into the chat (spend, clicks, conversions, campaigns, budgets).

## Steps
1. Check the connection ([connection.md](../shared/connection.md)). If it isn't connected, pass the connect reply on as it came and offer to work from pasted figures.
2. If several accounts are listed, ask which one and read nothing else until answered.
3. Read the account's totals for the last 30 complete days (spend, clicks, conversions, cost per conversion) and its campaigns (status, budget, spend, conversions, impression share lost to budget) ([tools.md](../shared/tools.md)).
4. Apply the tracking gate ([money-rules.md](../shared/money-rules.md) §3).
5. Choose three next asks by state:
   - tracking gate tripped → "check conversion tracking" first;
   - spend above zero → "find wasted spend" and "audit and rank fixes";
   - a budget-limited campaign with at least 10 conversions, and at or under the person's target if they gave one ([money-rules.md](../shared/money-rules.md) §5) → "should I raise the budget on <campaign>?".

## Rules
- Window: last 30 complete days. Budget-limited: at least 10% of impressions lost to budget.
- No waste figure is built on conversions when tracking is broken.
- This step changes nothing; say so in the closing line.

## Output
6-10 lines: account (name, customer ID, currency, demo label if any); 30-day spend, clicks, conversions, cost per conversion; enabled campaigns and how many are budget limited; a tracking warning if the gate trips; the 3 next asks; "Nothing in the account has been changed."

## Worked example

"Riverside Plumbing (123-456-7890), USD, last 30 days to 7 Dec: $4,212.40 spent, 1,180 clicks, 61 conversions, $69.06 each. 4 campaigns on; 'Drain Cleaning' loses 22% of its impressions to budget at $48.00 a conversion. Try: 1) 'Find my wasted spend' 2) 'Audit my account and rank fixes by money' 3) 'Should I raise the Drain Cleaning budget?'. Nothing in the account has been changed."

## Sources

- [Google Ads API: Reporting overview](https://developers.google.com/google-ads/api/docs/reporting/overview)
- [Google Ads Help: Get impression share data](https://support.google.com/google-ads/answer/7103314)
- [Store Growers: Google Ads audit](https://www.storegrowers.com/google-ads-audit/)
- [Adalysis: practical guide to Google Ads audits](https://adalysis.com/blog/a-practical-guide-to-google-ads-audits/)
