# Wasted spend: find it, then cut it

Find money spent on searches and keywords that don't pay back, and give the negatives and keyword pauses to make. A listed tool for them is used only when the person asks, and the change happens only after they confirm it; otherwise the steps are given for Google Ads. It works from the connected account or from search terms pasted into the chat. It changes nothing on its own.

## Inputs
Optional: account, target cost per conversion, campaign. Or search terms pasted into the chat with cost, clicks and conversions (and the campaign, if there is more than one).

## Steps
1. [connection.md](../shared/connection.md), then pick the account, or take the pasted search terms. If the Pipeyield connector is available, read the search terms from the account instead of asking the person to paste them.
2. Read campaigns and account totals (30 days) and apply the tracking gate ([money-rules.md](../shared/money-rules.md) §3).
3. Comparison CPA (§2).
4. Get the search terms for the last 90 days: run the search terms review if listed, and the search terms read for the detail ([tools.md](../shared/tools.md)). With pasted terms, use them as they are.
5. Off-topic terms (§3a): list them with their spend. Converting terms are never excluded.
6. No-results terms (§3a): list them separately, with their thresholds.
7. Keyword pauses: keywords meeting §4.
8. Per [money-rules.md](../shared/money-rules.md) §3c: **Waste** a month = off-topic term spend × 30.42 ÷ days read. **Spent with no results** a month = no-results term spend × 30.42 ÷ days read. Show both with their formulas. Never add one to the other.
9. Build numbered actions ([safety.md](../shared/safety.md)): one per campaign for its negatives (the list inside), one per keyword pause. Risk from each item's spend ÷ 30 against the account's daily spend.
10. For each action, give the numbered item with its undo ([safety.md](../shared/safety.md) rule 1): the listed tool that prepares it if the person asks for it, otherwise the steps in Google Ads. Check the negatives against the keyword list first, so none blocks a keyword that converts.
11. Watch list items get "check again at" amounts, not actions.

## Rules
- Negatives: phrase or exact match as §3b says; a phrase negative needs a fragment that is itself what makes at least 3 searches off-topic, and that no other search in the report contains.
- Never propose a negative that would block a keyword the business runs.
- Without the connector, work only from pasted search terms. If the person asks how to connect, follow [connection.md](../shared/connection.md).
- Typing yes in the chat doesn't confirm a change. Say in the closing line whether anything changed: with no tool listed, "I haven't changed anything".

## Output
1. Waste ($ a month, off-topic only) and Spent with no results ($ a month), each with its formula (money-rules §3c).
2. Numbered actions: negatives per campaign and keyword pauses, each with the steps in Google Ads (or the listed tool that prepares it) and the undo.
3. Watch list with recheck amounts; converting but costly terms listed, never excluded.
4. How to check it: paste a fresh search terms report after the changes, and the skill compares.

## Worked example

```
1. Add 5 negatives to "Plumbing - General"
   Current:  none of these 5 are negatives in this campaign
   Proposed: jobs, salary, reno (broad); [how to fix a leaking tap], [plumbing supply store] (exact)
   Evidence: 0 conversions in 90 days (9 Sep-7 Dec); all 5 off-topic (jobs, salary, DIY, Reno, supply store), $270.10
   Risk:     Low - its 30-day spend is $90.00, $3.00 a day (2.1% of daily spend), none converted
   Steps in Google Ads: Campaigns → Plumbing - General → Keywords → Negative keywords → add the 5 → Save
   Undo:     remove the 5 from the campaign's negative keywords list in Google Ads

2. Pause keyword "sewer line replacement" (phrase) in "Sewer"
   Current:  enabled
   Proposed: paused
   Evidence: $360.00, 40 clicks, 0 conversions in 30 days; 5.2 × comparison CPA $69.06 (no brand campaign to leave out), chance of bad luck about 0.5%
   Risk:     Medium - about $12.00 a day, 8.5% of daily spend
   Steps in Google Ads: Keywords → select "sewer line replacement" → Edit → Paused → Save
   Undo:     set the keyword back to enabled in the same place
```
Person: "Do 1 for me." No change tool is listed, so it gives the 5 negatives as a list with the steps above, and reports nothing as done. Item 2 is not touched. The search terms read doesn't show negatives, so once the person has added them, they check the campaign's negative keywords list in Google Ads.

## Sources

- [Google Ads Help: About negative keywords](https://support.google.com/google-ads/answer/2453972)
- [Google Ads Help: Account limits](https://support.google.com/google-ads/answer/6372658)
- [Google Ads Help: Add keywords (10-word limit)](https://support.google.com/google-ads/answer/7476658)
- [Google Ads API: system limits (80 characters)](https://developers.google.com/google-ads/api/docs/best-practices/system-limits)
- [Google Ads Help: Search terms report](https://support.google.com/google-ads/answer/2472708)
- [Google Ads API: CampaignCriterion](https://developers.google.com/google-ads/api/reference/rpc/latest/CampaignCriterion)
- [Google Ads API: shared sets](https://developers.google.com/google-ads/api/docs/targeting/shared-sets)
- [Optmyzr: keywords not converting (2-3 × target CPA)](https://www.optmyzr.com/blog/google-ads-keywords-not-converting/)
- [Rule of three (statistics)](https://en.wikipedia.org/wiki/Rule_of_three_%28statistics%29)
- [Adalysis: n-gram analysis for search terms](https://adalysis.com/blog/n-gram-analysis-the-secret-to-scalable-search-term-management-in-google-ads/)
