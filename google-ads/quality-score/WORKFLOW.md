# Quality Score: which part to fix first

Break Google Ads Quality Score down by its three parts for each keyword, and say which part to fix first. The score itself is a diagnostic, never a target.

## Inputs
- **Required:** keywords with their Quality Score and the status of each part (expected click-through rate, ad relevance, landing page experience), pasted into the chat. The connector doesn't offer the scores.
- **Optional:** the landing page address for each ad group; 30-day spend and clicks per keyword (for ranking).

## Steps
1. Take the pasted table with the scores. The connector gives keywords but not the score parts ([tools.md](../shared/tools.md)); if a part is missing from the table, say which parts are not checked.
2. Keywords with no score: mark "not scored" and give the reason. Don't treat them as problems.
3. For each scored keyword, list the parts below average. Those are the only parts to act on ([money-rules.md](../shared/money-rules.md) §10).
4. For a landing page part: quote the page's main heading and say whether it matches the keyword (a fetch only when the page is given and allowed).
5. For an ad relevance part: say which headline or ad group theme doesn't match, and propose a fix in the ad text rules ([ad-text-rules.md](../shared/ad-text-rules.md)).
6. For an expected click-through rate part: say what the ad text lacks, and name the fix; don't predict a change in cost per click.
7. Rank the fixes by 30-day spend of the keyword.

## Rules
- Never set or report a score target.
- We don't predict cost-per-click or position changes from a score change (our rule). Google says higher-quality ads can lead to lower prices (answer 140351), so don't rule the link out.
- Keep the score as Google shows it; don't convert it or average it.
- Changes to ads or pages are suggestions here; the person makes them, or google-ads-ad-refresh writes the ad text.

## Output
1. Summary: keywords read, scored, with a part below average, not scored.
2. Table: keyword, ad group, score, the three parts, first fix.
3. Fix list, ranked by spend.
4. Not scored, with the reason.
5. Not checked.

## Worked example

Pasted from the keyword table (fictional Riverside Plumbing, Sacramento):
| Keyword | Ad group | Score | Expected CTR | Ad relevance | Landing page | First fix |
|---|---|---|---|---|---|---|
| emergency plumber sacramento | Emergency | 7 | average | above average | below average | Landing page: the heading does not say emergency; quote it and propose a matching heading |
| drain cleaning sacramento | Drain | 4 | average | below average | average | Ad relevance: the ads say "sewer repair"; rewrite one headline with "drain cleaning" |
| water heater repair | Water Heaters | not scored | n/a | n/a | n/a | Not scored: not enough searches that exactly match the keyword for a score; no change |
Fix order by 30-day spend: "emergency plumber sacramento" first.

## Sources

- [Google Ads Help: Quality Score definition](https://support.google.com/google-ads/answer/140351)
- [Google Ads Help: Using Quality Score to guide optimizations](https://support.google.com/google-ads/answer/6167123)
- [Google Ads Help: About Quality Score](https://support.google.com/google-ads/answer/6167118)
- [Google Ads Help: Improve landing page experience](https://support.google.com/google-ads/answer/6238826)
