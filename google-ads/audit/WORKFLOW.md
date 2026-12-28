# Audit: what to fix first, in money a month

Find what to fix first in a Google Ads account, priced in money a month. It works from the connected account or from figures pasted into the chat. It gives the steps for each fix in Google Ads; it changes nothing.

## Inputs
Optional: account; target cost per conversion; period (default: last 30 complete days; search terms: last 90). Or the figures pasted into the chat.

## Steps
1. [connection.md](../shared/connection.md), then pick the account, or take the pasted figures. If the Pipeyield connector is available, read these figures from the account instead of asking the person to paste them.
2. Read: account totals for this period and the previous equal period; campaigns; keywords; search terms (90 days); budget pacing; change history (last 28 days); ads. Tool names are in [tools.md](../shared/tools.md). Skip any read that isn't offered and say so under "Not checked".
3. Tracking gate ([money-rules.md](../shared/money-rules.md) §3). If it trips, fix 1 is conversion tracking with the spend at stake, and steps 5-6 use relevance rules only.
4. Comparison CPA (§2).
5. Search terms (§3a, §3c): Waste = off-topic term spend × 30.42 ÷ days read. No-results terms are a separate fix, priced the same way.
6. Keywords to pause (§4): sum their spend; × 30.42 ÷ 30.
7. Room to grow: with a target from the person, campaigns passing the budget-raise rule (§5); each one's daily budget × 20% × 30.4. Without a target, no amount: name the campaigns that lose 10% or more to budget, and ask what the person is willing to pay for a conversion.
8. CPA trend: this period vs the previous one; name the campaign that moved most, and any change-history item in it on or just before the turn.
9. Ads: ads not fully approved (with Google's policy topic), ad groups with no responsive search ad, ad strength counts (as a hint only).
10. Pacing: campaigns "ahead" or "behind" this month. Never show a projected month above 30.4 × the daily budget: show the cap, and say Google doesn't charge above it ([money-rules.md](../shared/money-rules.md) §10).
11. Rank fixes by money a month (§8). Unpriced findings come after priced ones, marked "not priced". Each fix names the skill that gives its steps.

## Rules
- Without the connector, work only from pasted figures. If the person asks how to connect, follow [connection.md](../shared/connection.md).
- This step changes nothing. Every fix is given with its evidence, risk, the steps in Google Ads and how to reverse it.
- Never suggest a negative that is a brand term or a converting search term.
- End with: "Say 'fix 1' (or any number) and I'll give you the steps in Google Ads."

## Output
1. Header: account, period, currency (demo label if any).
2. Three numbers: Waste ($ a month, off-topic searches only, per §3c), Room to grow ($ a month, or "needs your target"), CPA trend (% vs previous period).
3. Top 5 fixes: #, fix, $ a month, evidence, skill that gives its steps (`google-ads-wasted-spend`, `google-ads-optimize`, `google-ads-ad-refresh`, `google-ads-extensions`, `google-ads-changes`).
4. Not checked.
5. The "fix 1" line.

## Worked example

Riverside Plumbing, 8 Nov-7 Dec (search terms 9 Sep-7 Dec), USD.
- Waste **$356.32 a month**: 17 off-topic search terms, $1,054.20 in 90 days, scaled to a month (× 30.42 ÷ 90).
- Spent with no results (not waste): 1 keyword ("sewer line replacement", $360.00, 40 clicks, 0 conversions in 30 days) → $365.04 a month. No search term is past 5 × CPA; 6 are on the watch list.
- Room to grow **needs your target**: "Drain Cleaning" loses 22% to budget at $48.00 per conversion. What are you willing to pay for a conversion?
- CPA trend: $69.06 vs $58.40 the 30 days before (+18%); most of the rise is in "Water Heaters", whose budget changed on 3 Dec. No campaign is a brand campaign or has far cheaper conversions, so $69.06 is also the comparison CPA.

| # | Fix | $ a month | Evidence | Skill |
|---|---|---|---|---|
| 1 | Pause "sewer line replacement" | 365 | $360.00, 40 clicks, 0 conv. (5.2 × comparison CPA) | google-ads-wasted-spend |
| 2 | Exclude 17 off-topic search terms | 356 | jobs, DIY, places not served; 0 conversions | google-ads-wasted-spend |
| 3 | Look at the 3 Dec "Water Heaters" budget change | not priced | CPA up since that day | google-ads-changes |
| 4 | Decide on the "Drain Cleaning" budget | not priced | 22% lost to budget, CPA $48.00; needs your target | google-ads-optimize |
Not checked: networks, location option, conversion action settings.

## Sources

- [Google Ads API: Reporting overview](https://developers.google.com/google-ads/api/docs/reporting/overview)
- [Google Ads Help: Get impression share data](https://support.google.com/google-ads/answer/7103314)
- [Google Ads Help: Change history](https://support.google.com/google-ads/answer/19888)
- [Google Ads Help: Undo changes](https://support.google.com/google-ads/answer/2454137)
- [Store Growers: Google Ads audit](https://www.storegrowers.com/google-ads-audit/)
- [Adalysis: practical guide to Google Ads audits](https://adalysis.com/blog/a-practical-guide-to-google-ads-audits/)
- [Optmyzr: keywords not converting (2-3 × target CPA)](https://www.optmyzr.com/blog/google-ads-keywords-not-converting/)
- [Rule of three (statistics)](https://en.wikipedia.org/wiki/Rule_of_three_%28statistics%29)
