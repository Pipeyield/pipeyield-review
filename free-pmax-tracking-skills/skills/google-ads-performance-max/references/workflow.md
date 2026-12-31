# Performance Max: what the reports show

Read a Performance Max campaign from pasted asset group, combination, search theme and search terms reports. Say what carries results, what is too early to judge, and what to check before any change. This skill changes no setting.

## Inputs
- **Required:** rows pasted from the Performance Max reports for the last 30 days: asset group or combination, spend, conversions, and conversion value if used; search terms or search themes if available.
- **Optional:** campaign goal; target CPA or target ROAS if set; what the business sells and where.

## Steps
1. Work only from the pasted reports, and say so in the Not checked line.
2. Summary: campaign, asset groups, days, spend, conversions, value.
3. For each asset group: cost per conversion. Below 30 conversions in 30 days, judge it "too early to judge" (money-rules §10). At 30 or more, compare with the comparison CPA (money-rules §2).
4. Asset combinations: list the best combinations as the report ranks them, if pasted. Google lists the top 6 per category, with no labels; don't call any combination weakest.
5. Search themes: count them against the limit of 50 per asset group. Suggest a paste-ready list only when no buy-now theme is present; use the keyword rules (keyword-rules).
6. Search terms: apply the search term verdicts (money-rules §3a). List off-topic terms as negatives, by the rules in money-rules §3b; never exclude a converting term.
7. For a budget question, say that these reports alone don't decide it. Always give all three conditions for a raise (money-rules §5), also the ones that are met, say which figure is missing, and suggest no budget change from these reports. One condition is impressions lost to budget: for Performance Max this figure covers only Google Search; if the column is empty, say so. For a bid question, say that there is no rule for changing a bid (money-rules §5).

## Rules
- No judgement below 30 conversions in 30 days; no cut from a small group.
- An asset group above the comparison CPA is not cut on that alone: Google says such groups still contribute and advises against removing them on this data alone (answer 13872527).
- No setting changes from this skill, and no claim that one is offered.
- Search themes: at most 50 per asset group.
- Off-topic search terms follow the rules in money-rules §3b; check how Google applies negatives to Performance Max before adding any.
- If a broad or phrase negative depends on whether the business takes a kind of job, ask that first. Offer no such negative before the answer, not even as a next step such as "if you don't do this, add …".

## Output
1. Summary line.
2. Asset group table with judgements.
3. Best combinations, as ranked by the report.
4. Search theme count and any paste-ready list.
5. Off-topic search terms to exclude, each as a negative with its spend, then the total of those rows. Under the list, this line: "Check each word against searches your customers use."
6. Not checked: asset detail, audience signals and placements unless pasted.

## Worked example

Pasted from the asset group report (fictional Riverside Plumbing, last 30 days, USD):
| Asset group | Spend | Conversions | Cost per conversion | Judgement |
|---|---|---|---|---|
| Emergency | $1,240.00 | 31 | $40.00 | Above 30 conversions; cost per conversion below the $60.00 target the person gave: keep |
| Gas Fitting | $380.00 | 4 | $95.00 | Too early to judge (4 conversions, under 30); not a cut |
Search terms: "plumber jobs sacramento" (off topic, $14.10, 0 conversions) listed as an exact negative; "emergency plumber sacramento" converts, kept.

## Sources

- Google Ads Help: Asset group reporting for Performance Max, answer 13872527
- Google Ads Help: Search terms report in Performance Max, answer 16327396
- Google Ads Help: Search themes with Performance Max, answer 14767319
- Google Ads API: Performance Max reporting
- Our rule: money-rules §10 (30-conversion rule, as for Target CPA in §6)
