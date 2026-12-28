# Budget pacing: on track, ahead or behind this month

Check whether a connected account is on pace to spend its budget this month, project the month, and show which campaigns are limited by budget. This step changes nothing.

## Inputs
- **Required:** a connected account, or daily spend and daily budget per campaign pasted into the chat.
- **Optional:** campaign; month (default: the current month).

## Steps
1. Read the campaigns and their daily budgets with the connector ([connection.md](../shared/connection.md), [tools.md](../shared/tools.md)). If the account isn't connected, ask for the pasted figures.
2. Read spend by day for the month so far. If a day is missing, say so and leave it out of the projection.
3. Work out expected to date, pace and projected month for each campaign ([money-rules.md](../shared/money-rules.md) §10). Label every projection "at this rate", and cap it at 30.4 × the daily budget (money-rules §10); say that spend above the cap isn't charged.
4. Mark each campaign ahead, on pace or behind with the thresholds.
5. Check budget limits: a campaign losing 10% or more of its impressions to budget is budget limited.
6. Any change a pacing result suggests (a budget step, a pause) is a suggestion for google-ads-optimize, with the steps in Google Ads.

## Rules
- Daily spend can run above the daily budget on some days; judge the month.
- Google's caps: a month is charged up to 30.4 × the daily budget, and one day can spend up to 2 × the daily budget (answer 6385083). Cap the projected month at 30.4 × the daily budget and say spend above it isn't charged.
- Don't call a campaign "behind" on its first days; show it, and say how many days are complete.
- This step changes nothing. End with the "fix 1" line only when there is a fix to show.

## Output
1. Header: account, month, days elapsed, days left.
2. Table: campaign, daily budget, spend to date, expected to date, pace, projected month.
3. Budget-limited campaigns, with the money at stake in a month.
4. Next step: "Say 'fix 1' (or any number) and I'll give you the steps in Google Ads."
5. Not checked: anything the reads don't show.

## Worked example

Riverside Plumbing (fictional), 12 days into a 31-day month (USD). "Drain Cleaning" has a daily budget of $30.00 and spent $396.00 in the first 12 days.
- Expected to date: $30.00 × 12 = $360.00. Pace: $396.00 ÷ $360.00 = 1.10, ahead.
- Projected month: $396.00 ÷ 12 × 31 = $1,023.00 at this rate, against a month cap of $30.00 × 30.4 = $912.00. Spend above the cap isn't charged, so the projection is shown capped at $912.00.
- Lost to budget: 22% of impressions, so the campaign is budget limited. Fix: a budget raise of at most 20% through google-ads-optimize, if the raise rule holds, with the evidence.
- "Water Heaters" ($25.00 a day): spent $252.00, expected $300.00, pace 0.84, behind. Projected $651.00. Not a cut; check the budget change of 3 Dec in google-ads-changes first.

## Sources

- [Google Ads Help: Average daily budgets](https://support.google.com/google-ads/answer/6385083)
- [Google Ads Help: Limited by budget](https://support.google.com/google-ads/answer/2616012)
- [Google Ads Help: Get impression share data](https://support.google.com/google-ads/answer/7103314)
- Our rule: money-rules.md §10 (no Google page found for pacing thresholds)
