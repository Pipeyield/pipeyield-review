# Performance Max: what the reports show

Read a Performance Max campaign from pasted asset group, combination, search theme and search terms reports. Say what carries results, what is too early to judge, and what to check before any change. This skill changes no setting.

## Inputs
- **Required:** rows pasted from the Performance Max reports for the last 30 days: asset group or combination, spend, conversions, and conversion value if used; search terms or search themes if available.
- **Optional:** campaign goal; target CPA or target ROAS if set; what the business sells and where.

## Steps
1. No Performance Max read is offered by the connector yet. Work only from the pasted reports, and say so in the Not checked line.
2. Summary: campaign, asset groups, days, spend, conversions, value.
3. For each asset group: cost per conversion. Below 30 conversions in 30 days, judge it "too early to judge" ([money-rules.md](../shared/money-rules.md) §10). At 30 or more, compare with the comparison CPA ([money-rules.md](../shared/money-rules.md) §2).
4. Asset combinations: list the best combinations as the report ranks them, if pasted. Google lists the top 6 per category, with no labels; don't call any combination weakest.
5. Search themes: count them against the limit of 50 per asset group. Suggest a paste-ready list only when no buy-now theme is present; use the keyword rules ([keyword-rules.md](../shared/keyword-rules.md)).
6. Search terms: apply the search term verdicts ([money-rules.md](../shared/money-rules.md) §3a). List off-topic terms for the negatives job; never exclude a converting term.
7. Hand any budget question to google-ads-optimize, which gives the steps in Google Ads. For a bid question, say that there is no rule for changing a bid ([money-rules.md](../shared/money-rules.md) §5).

## Rules
- No judgement below 30 conversions in 30 days; no cut from a small group.
- An asset group above the comparison CPA is not cut on that alone: Google says such groups still contribute and advises against removing them on this data alone (answer 13872527).
- No setting changes from this skill, and no claim that one is offered.
- Search themes: at most 50 per asset group.
- Off-topic search terms follow the negatives rules; check how Google applies negatives to Performance Max before adding any.

## Output
1. Summary line.
2. Asset group table with judgements.
3. Best combinations, as ranked by the report.
4. Search theme count and any paste-ready list.
5. Off-topic search terms for the negatives job.
6. Not checked: asset detail, audience signals and placements unless pasted.

## Worked example

Pasted from the asset group report (fictional Riverside Plumbing, last 30 days, USD):
| Asset group | Spend | Conversions | Cost per conversion | Judgement |
|---|---|---|---|---|
| Emergency | $1,240.00 | 31 | $40.00 | Above 30 conversions; cost per conversion below the $60.00 target the person gave: keep |
| Gas Fitting | $380.00 | 4 | $95.00 | Too early to judge (4 conversions, under 30); not a cut |
Search terms: "plumber jobs sacramento" (off topic, $14.10, 0 conversions) listed for the negatives job; "emergency plumber sacramento" converts, kept.

## Sources

- [Google Ads Help: Asset group reporting for Performance Max](https://support.google.com/google-ads/answer/13872527)
- [Google Ads Help: Search terms report in Performance Max](https://support.google.com/google-ads/answer/16327396)
- [Google Ads Help: Search themes with Performance Max](https://support.google.com/google-ads/answer/14767319)
- [Google Ads API: Performance Max reporting](https://developers.google.com/google-ads/api/docs/performance-max/reporting)
- Our rule: money-rules.md §10 (30-conversion rule, as for Target CPA in §6)
