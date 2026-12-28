# Change history: what changed, and how to reverse it

Show what changed in a Google Ads account, line changes up with moves in results, and reverse a change when the person asks: through a listed undo tool, or with the steps in Google Ads. It works from the connected account or the change history pasted into the chat. It changes nothing on its own; an undo happens only through a listed tool, after the person confirms it.

## Inputs
Optional: account; period within the last 28 days; campaign; a change to undo. Or the change history pasted into the chat.

## Steps
1. [connection.md](../shared/connection.md), then pick the account, or take the pasted history.
2. Read the change history for the period ([tools.md](../shared/tools.md)), and group the changes by day and campaign.
3. Name each change in plain words, with the tool or source that made it, when the history shows it.
4. For a change the person picks: compare 7 days before and 7 days after (spend, conversions, CPA), excluding the day of the change. Label it "where it moved, not proof of cause".
5. Undo request: if an undo tool is listed in this session and the person asks, use it and give them any Pipeyield link it returns; the undo happens only when they confirm it, and nothing is reported as undone until a fresh read shows it. If no undo tool is listed, say so and give the steps in Google Ads: Change history → find the change → Undo, for most changes from the last 30 days. If Google Ads doesn't offer undo for that change, give the manual reverse (the old value, where the change history shows it).
6. Changes made by someone else in the account: give the same steps; say the history shows what changed, not always who made it.

## Rules
- Window: the connector reads the last 28 days (Google keeps 30). Older questions get "not available here; Google Ads' own change history goes back 2 years".
- Before/after: two 7-day windows of equal length; at least 7 full days after the change, or it says "too early to tell".
- Never say a short or empty list means nothing else changed (some changes, such as Google Ads Editor, may be missing from this history).
- Typing yes in the chat doesn't confirm a change. Say in the closing line whether anything changed; with no undo tool listed, it is "I haven't changed anything".

## Output
1. Changes grouped by day and campaign, in plain words.
2. For a chosen change: the before/after figures, labelled.
3. For an undo: with no undo tool listed, the steps in Google Ads and "I haven't changed anything". With one listed, what it returns, and "Not undone yet" until the person has confirmed; the read-back follows.

## Worked example

"Last 14 days in Riverside Plumbing: 3 Dec, 'Water Heaters' budget changed (Google Ads website); 5 Dec, 6 negatives added in 'Plumbing - General' (Google Ads website). 'Water Heaters', 7 days before vs after 3 Dec: spend $412 → $569 (+38%), conversions 7 → 7, CPA $58.86 → $81.29. That shows where the cost moved, not proof the budget change caused it." Asked to undo the 5 Dec negatives: "In Google Ads, open Change history, find the 5 Dec change and choose Undo, or remove the 6 negatives from the campaign's negative keywords list. I haven't changed anything."

## Sources

- [Google Ads Help: Change history](https://support.google.com/google-ads/answer/19888)
- [Google Ads Help: Undo changes](https://support.google.com/google-ads/answer/2454137)
- [Google Ads API: change events](https://developers.google.com/google-ads/api/docs/change-event)
