# New campaign: a paused plan and a Google Ads Editor sheet

Plan a new Google Ads Search campaign, set to start paused, checked against the account's existing keywords. The person builds it in Google Ads. It changes nothing.

## Inputs
Website or the service to advertise; budget; locations; goal. Optional: a plan from [google-ads-campaign-plan](../campaign-plan/WORKFLOW.md); the account's existing keywords, connected or pasted.

## Steps
1. [connection.md](../shared/connection.md), then pick the account, or take the pasted keywords. Read the existing campaigns and keywords when a read is offered ([tools.md](../shared/tools.md)).
2. Build the plan under the campaign-plan rules ([money-rules.md](../shared/money-rules.md) §9): budget, bidding, locations, networks, ad groups, keywords and match types, negatives, ads and assets.
3. Check the budget with the account's own CPC for the closest existing keywords, when available.
4. Check overlap: a planned keyword that already runs elsewhere in the account is dropped or moved, never duplicated, and said so.
5. Write the Google Ads Editor sheet (one row per keyword: campaign, ad group, keyword, match type; separate rows for negatives and ads), with status set to paused.
6. Give the import steps. Say that turning it on is the person's own step in Google Ads.
7. After the person imports it, read it back when a read is offered: it should show paused, with the budget and ad groups from the plan.

## Rules
- Created paused, always.
- Daily budget = monthly ÷ 30.4; a CPA target only under §6.
- Before it is turned on, conversion tracking must pass the gate (or, for a brand-new account, a tested conversion).
- This step changes nothing. Say so in the closing line.

## Output
1. The plan, adjusted to the account: real CPCs for similar keywords, conversion actions, and any overlap.
2. The Editor sheet, set to paused, and the import steps.
3. The checks to make after import and before turning it on.

## Worked example

"Water Heaters - Sacramento": $20.00 a day ($608 a month); 2 ad groups ("Water heater repair", "Water heater install"); account CPC for similar keywords $5.80 → 104 clicks a month ≈ 1 ad group per the 100-click floor, so the plan says the second ad group will learn slowly and gives $1,160 a month for both. Overlap: "water heater repair" already runs in "Plumbing - General" → moved out of the new plan. The Editor sheet is set to paused. After import, a read shows it paused. Turning it on is a separate step, and the plan says it can spend up to $40 a day (Google may spend up to 2 × the daily budget on a day).

## Sources

- [Google Ads API: create campaigns](https://developers.google.com/google-ads/api/docs/campaigns/create-campaigns)
- [Google Ads Help: Average daily budgets](https://support.google.com/google-ads/answer/6385083)
- [Google Ads Help: Location options](https://support.google.com/google-ads/answer/1722038)
- [Google Ads Help: Search partners](https://support.google.com/google-ads/answer/1722047)
- [Google Ads Help: Target CPA](https://support.google.com/google-ads/answer/6268632)
- [Google Ads Help: Target ROAS](https://support.google.com/google-ads/answer/6268637)
