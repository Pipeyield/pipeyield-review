# Keywords and budgets: suggested steps

Suggest careful changes to keywords and budgets in a Google Ads account, in small steps, each with its evidence, the steps in Google Ads and how to reverse it. It works from the connected account or figures pasted into the chat. It changes nothing.

## Inputs
Optional: account; target cost per conversion or ROAS; campaign; a change the person has in mind. Or the figures pasted into the chat.

## Steps
1. [connection.md](../shared/connection.md), then pick the account, or take the pasted figures.
2. Read campaigns, keywords, budget pacing and change history ([tools.md](../shared/tools.md)). Apply the tracking gate and set the comparison CPA ([money-rules.md](../shared/money-rules.md) §2-3).
3. Remove from consideration: anything whose same setting changed in the last 7 days; any campaign whose bid strategy, conversion goal or keywords changed in the last 7 days (§5).
4. Find candidates, each against its rule in §4-6: keyword pause; budget up; a CPA or ROAS target.
5. If the person asked for a specific change, check it against the same rules. If it breaks one (for example a 50% step), propose the in-rule version and explain; offer theirs only as a separate High-risk item if they insist.
6. Pacing: list campaigns ahead (> 5% over) or behind (> 10% under) as the pacing read defines; a budget step only if the budget rules also hold.
7. Write numbered actions ([safety.md](../shared/safety.md)): evidence, risk, the steps in Google Ads, the undo.
8. Give the date each one can be judged (14 days, §5). Ask the person to paste the result, or to ask for a read, after they've made the change.

## Rules
- 20% maximum step on any bid, budget or target. Never suggest a bid change or a lower budget from cost per conversion: §5 has no rule for it. If the person asks for one, say so.
- Any increase in the total budget is its own action.
- A CPA or ROAS target only under §6 (30 conversions in 30 days), starting at the actual CPA or ROAS.
- Budget up on a campaign with a Target CPA or Target ROAS: check the target against the actual figure first (money-rules §6, Google's change from 17 August 2026). If the target needs to move, it is its own action. Keep the daily budget comfortably above average daily spend.
- Never pause the last enabled keyword of an ad group without saying the ad group stops serving.
- Never pause brand keywords on numbers alone.
- This step changes nothing. Say so in the closing line.

## Output
1. Findings by type with their numbers.
2. Numbered actions, each with the steps in Google Ads.
3. The date to judge each action, and the undo for each.

## Worked example

```
1. Raise the daily budget of "Drain Cleaning"
   Current:  $30.00 a day
   Proposed: $36.00 a day (+20%, +$182.40 a month)
   Evidence: 22% of impressions lost to budget; 19 conversions at $48.00 vs the person's target of $60.00 (8 Nov-7 Dec); budget unchanged for 28 days
   Risk:     Medium - adds spend
   Steps in Google Ads: Campaigns → Drain Cleaning → Settings → Budget → $36.00 → Save
   Undo:     set it back to $30.00 in the same place
```

## Sources

- [Google Ads Help: Average daily budgets](https://support.google.com/google-ads/answer/6385083)
- [Google Ads Help: Bid strategy statuses (learning)](https://support.google.com/google-ads/answer/13020501)
- [Google Ads Help: Smart Bidding on Display (20% step, wait a week)](https://support.google.com/google-ads/answer/10276704)
- [Google Ads Help: Target CPA](https://support.google.com/google-ads/answer/6268632)
- [Google Ads Help: Target ROAS](https://support.google.com/google-ads/answer/6268637)
- [Google Ads Help: Get impression share data](https://support.google.com/google-ads/answer/7103314)
- [Google Ads Help: Changes to target-based bid strategies](https://support.google.com/google-ads/answer/17061251)
- [Google Ads Help: FAQ about changes to target-based bid strategies](https://support.google.com/google-ads/answer/17125145)
- [Google Ads API: keyword status values](https://developers.google.com/google-ads/api/reference/rpc/latest/AdGroupCriterionStatusEnum.AdGroupCriterionStatus)
- [Store Growers: Target CPA (20-30% steps, 1-2 weeks)](https://www.storegrowers.com/target-cpa/)
- [Optmyzr: keywords not converting (2-3 × target CPA)](https://www.optmyzr.com/blog/google-ads-keywords-not-converting/)
- [Rule of three (statistics)](https://en.wikipedia.org/wiki/Rule_of_three_%28statistics%29)
