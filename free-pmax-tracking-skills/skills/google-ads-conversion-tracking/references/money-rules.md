# Money rules (the numbers every Google Ads job uses)

One place for every threshold, so two skills never disagree. Each rule says what it's for and why the number is what it is. When a rule can't be applied (for example, no conversion data), say so and fall back to the rule's "if not" line. Never loosen a number to produce a finding.

## 1. Which data window
- **Default window:** the last 30 complete days, ending yesterday, in the account's time zone.
- **Search terms:** the last 90 complete days when the tool allows it, because single terms carry little traffic.
- **Conversion delay:** if the person says leads take days to show up as conversions (calls, offline imports, long sales cycles), end the window that many days ago. Otherwise, treat the last 3 days as possibly incomplete and say so when they matter.
- **Equal periods:** any comparison uses two windows of the same length.

## 2. The comparison CPA (what "too expensive" is measured against)
In this order:
1. The person's own target cost per conversion, if they gave one.
2. The total cost ÷ total conversions, over the same window, of the campaigns that stay in. Brand conversions are cheap; with them in, ordinary keywords look too expensive.
   - Leave out campaigns named as brand ("brand" or "branded" in the name, but not "non-brand" or "competitor brand").
   - Then leave out any other campaign with at least **10 conversions** whose cost per conversion is **half or less** of that of the other campaigns still in, cheapest first, and check again after each one.
   - Say which campaigns were left out, and why. Never call a campaign left out for its price a brand campaign.
   - Example: $9,000 for 100 conversions is $90.00 each, but the brand campaign brought 40 of them for $400. Without it: ($9,000 − $400) ÷ (100 − 40) = $143.33. A keyword with $480 and no conversion is at 5.3 × the first figure and 3.3 × the second, so §4 doesn't pause it.
   - Pasted search terms: leave out the brand campaigns' rows and the searches with the business's own name.
3. If the account has conversions, but only one campaign had them, or nothing that stays in converted, or the data has neither campaigns nor search terms: there is no safe comparison CPA. Suggest no pause and no bid or budget change that rests on cost per conversion. Ask whether the conversions came from brand searches, or for a target cost per conversion. If the person says the one campaign's conversions aren't brand conversions, its cost per conversion is the comparison CPA.
4. If the account has no conversions at all in the window: there is no comparison CPA. Use relevance rules only (3a) and say why.

## 3. Tracking gate (check first, every time)
If the account (or the campaign being judged) spent at least **3 × the comparison CPA, or at least 100 clicks**, in the window and recorded **0 conversions**, conversion tracking may be broken. Say "may be broken", never stronger.
- With no comparison CPA (0 conversions and no target given), use the 100-click line only; under 100 clicks, say there is too little data and ask for a target cost per conversion.
- Then: make no decision that rests on conversions. Relevance rules only. The first finding is "check conversion tracking", with the spend at stake.
- Why: with tracking broken, every term looks like waste, and cutting on that would cut the good ones too.
- **Conversions that stop partway:** a whole period can hide this.
  - **With daily figures:** leave today out, and count only days that are in the figures. Look for a day after which no conversion was recorded while clicks went on. If fewer than 5 conversions were expected on those days at the earlier rate, don't raise it. Otherwise say so first, with the days ("none recorded from 10 to 15 May"). With 7 or more full days without one, say that tracking may be broken; with fewer, that it's too early to judge. If the figures end before yesterday, ask for the days after them, because those show whether it's still happening. Don't write "since 9 May": give the first and last day without a conversion.
  - **With totals only:** compare the period's conversions with what its clicks would have brought at the earlier period's rate. If that expected number is 5 or more, and at least a tenth of them are missing, ask the person to paste cost, clicks and conversions by day. Otherwise put "conversions by day" under "Not checked", because growth can hide a stop.
  - Until the count has been checked, write "recorded" leads or conversions, also in a client's text.

## 3a. Search terms: verdicts
| Verdict | Rule (all parts must hold) | Why |
|---|---|---|
| **Exclude (off-topic)** | The term asks for something the business doesn't offer (jobs, careers, salary, free when the business doesn't offer it free (ask if unsure), DIY or how-to when it sells a service (for software and SaaS, a how-to query on the product's own topic is not off-topic: ask, or keep), a place it doesn't serve (if the person neither named the place nor said they work only elsewhere, ask first: §3b), a product it doesn't sell, another company's login or support). Any spend. | Meaning, not numbers: one click is enough when the term can never buy |
| **Exclude (no results)** | 0 conversions, spend ≥ **5 × comparison CPA**, and ≥ **10 clicks** | In a list of hundreds of searches, some healthy ones show zero conversions by luck at 2 × CPA; at 5 × CPA the chance is about 0.7% for each (ppc-math). 10 clicks stops one expensive click deciding it |
| **Watch** | 0 conversions, not off-topic, and not yet Exclude (no results) | Not enough evidence yet. Check again at 5 × CPA, or at 10 clicks if spend is already past 5 × CPA |
| **Keep** | Any conversion in the window | A converting term is never excluded. It is **costly** when its cost per conversion ≥ 1.5 × comparison CPA: list it with its spend and conversions, and suggest no change from it |
| **Never exclude** | The business's own brand or product names; a term identical to a keyword the account bids on | Brand traffic is the cheapest; excluding a bid keyword blocks it entirely |

## 3b. Negative keywords: which match type and where
- **Exact negative** for one specific search. An exact negative also covers misspellings and capitals, not plurals or synonyms.
- **Phrase negative** for a 1-3 word fragment when all of these hold: the fragment is itself what makes the searches off-topic (for example a place not served or a product not sold; not "repair" in "repair jobs"); it appears in **3 or more** Exclude (off-topic) terms; every term in the report that contains it is off-topic, and none converted; and no keyword the account bids on, and no brand or product name of the business, contains it. Never build one from Exclude (no results) or Watch terms: an Exclude (no results) term gets an exact negative only, and a Watch term gets none.
- **Broad negative** only for a single word that is always wrong for this business (for example "salary" for a plumber), and only after the customer check and after checking it blocks none of the account's keywords.
- **A place the person says they don't serve:** one search is enough, and the 3-term rule doesn't apply. Use the place name as a negative (broad for one word, phrase for two or more) only when all of these hold: it passes the customer check; it isn't part of the name of a place they do serve ("Portland" would also block "South Portland"); and it blocks none of the account's keywords. A real customer may type the name for another reason: a street in the area served, another meaning ("bathroom reno"), or a move from that place. If any of the three conditions fails, use only exact negatives.
- **A place the person didn't mention** isn't off-topic yet. Ask whether they serve it. Until then, keep it out of the list to paste, in any match type, and out of the waste total, and name its spend beside the question. But if they have said that they work only in certain places, every other town counts as not served. If a search names a district inside one of those places, ask about that district.
- **Customer check, before any broad or phrase negative goes on the list:** take the word that makes the searches off-topic and write down one search a real customer of this business could type with it, also when no such search is in the report. Realistic, not merely imaginable. If there is one, use only exact negatives for the searches seen: no broad negative with that word, and no phrase negative that contains it, however long. Name that customer search. One exception, for a starter list with no report yet: a longer phrase may stay when no likely customer would type the whole phrase, for example "how to become" for a company that sells HR software. It depends on the business: "jobs" is out for a plumber, because a customer can type "plumber for small jobs"; "free" can be right for a business where nothing is free and that doesn't want those searches.
- **Say it under the list:** "Would also block:" with each word you found a customer search for, and that search. Never write that you found none, or that the list blocks no customers. Then this line: "Check each word against searches your customers use." Where you used exact negatives instead, add that new searches with that word can still get through.
- **Where:** in the campaign the term ran in. Use a shared negative list only when the same negative belongs in **3 or more** campaigns.
- **Conflict check:** before proposing any negative, test it against every keyword in the same campaign. If it would block one, drop it and say so. If no keywords were given or read, say the check wasn't run and ask for the keyword list.

## 3c. The waste figure (one rule, every skill)
- **Waste** = spend on **Exclude (off-topic)** search terms only: searches that don't fit what the business sells. Nothing else is called waste.
- Spend on **Exclude (no results)** terms and on keywords meeting §4 is reported on its own line, **"Spent with no results"**. It is a cut to consider, not waste: those searches fit the business and may still convert.
- **A month:** spend in the window × 30.42 ÷ days in the window (30.42 is an average month, about 365 ÷ 12, the figure every skill uses). Always say it was scaled, for example "$54.50 in 90 days, about $18.42 a month". It is not the 30.4 in §10: that is Google's limit on what a daily budget can be charged in a month, a different figure.
- **Exact math (skills):** for the same terms and days, every skill gives the same figure to the cent. Add the raw cost of each term as given (no rounding per term), multiply by 30.42, divide by the days read, then round once to 2 decimals, halves away from zero (0.005 → 0.01). Show both figures with 2 decimals. A tool's own month figure may be rounded to whole units ("about $1,965 a month"). Show the figure from the math above, with 2 decimals, and say it was scaled. Worked out on the same days and rounded to whole units, a skill's figure matches it or is 1 more or less. If the person compares the two, check that both cover the same days first.
- **Report total:** work it out with code where you can. Otherwise add up the rows of each verdict (§3a) first, then those sums, and check the result against the rows again before you write it. Without code, show those sums, put "about" before the report's total spend, and leave out its total clicks.
- **Labels:** two skills can label a how-to search for a software seller differently (off-topic, or ask). The figures still follow the math above.
- Say "at least" only when rows were cut (a row cap, or the person says the paste is partial). Google leaves some low-volume searches out of every search terms report; say that once, in the summary, not as "at least".
- Why: a search that fits the business but hasn't converted yet is a judgement on evidence; a search for something the business doesn't sell is lost money whatever happens next. The headline number must only count the second.

## 4. Keywords: pause
Pause a keyword when it has **0 conversions**, spend ≥ **5 × comparison CPA**, and ≥ **20 clicks** in the window.
- Why stricter than search terms: pausing a keyword removes every search it brings in. At 5 × CPA the luck chance for one keyword is below 1%. A lower line would name healthy keywords by luck in accounts with many keywords.
- Never pause the last enabled keyword in an ad group without saying the ad group will stop serving.
- Never pause brand keywords on numbers alone; ask.

## 5. Bids, targets and budgets
| Rule | Number | Why |
|---|---|---|
| Biggest single change to a bid, budget, or target CPA/ROAS | **20%** up or down | Our rule. Google's own 20% step is for Smart Bidding targets on Display; on Search, a small step keeps the effect readable and the spend risk small. Budget changes don't restart learning, so for budgets this is a spend-control rule |
| Wait before changing the same setting again | **7 days**, or one conversion delay if longer | Our rule. Google's Display advice: change by 20%, then wait a week |
| Wait before judging a change | **14 days**, or two conversion delays if longer | Our rule. Google says to wait 1 to 2 conversion cycles to evaluate a change (answer 17061251) |
| Don't propose changes to a campaign whose bid strategy, conversion goal or keyword set changed in the last | **7 days** | Those changes put Smart Bidding in its learning status, which lasts up to 7 days |
| Raise a campaign budget | ≥ **10%** of impressions lost to budget, ≥ **10 conversions** in the window, and CPA ≤ the person's own **target cost per conversion** | Only feed what already works |
| Higher total budget | Its own action, with the extra cost a month | No silent new spend |

**No target, no raise.** The comparison CPA (§2) shows which campaign is cheaper, not whether more spend pays. Without a target, say how much the campaign loses to budget and what its conversions cost, and ask what the person is willing to pay for a conversion. With a raise, give the extra cost a month, and never promise that the extra money brings conversions at the same cost.

**No rule for changing a bid or lowering a budget.** With few conversions in 30 days, a healthy keyword or campaign can look too expensive by chance alone. Never suggest these changes from cost per conversion. If the person asks for one, say that this version has no rule for it, and keep to the 20% step and the waits above.

## 6. Smart Bidding readiness
- **Maximize conversions:** fine once conversion tracking passes the gate in rule 3.
- **Target CPA:** recommend only when the campaign has ≥ **30 conversions in the last 30 days**. Google lets a CPA target start with no history, but recommends 30 conversions in 30 days to judge it, and practitioners use the same bar. Start the target at the campaign's actual CPA over that window (or up to 20% above it), never lower.
- **Target ROAS:** only with conversion values set, and ≥ **30 conversions in the last 30 days** (Google's hard minimum on Search is 15; below 30 the target is mostly noise). Start at the campaign's actual ROAS, and lower it gradually.
- **Under 30 conversions a month:** Maximize conversions with no target (tracking working), or Maximize clicks with a CPC cap (no tracking yet).
- **Budget-limited campaigns on Target CPA or Target ROAS** (Google's change, in effect from 17 August 2026, rolled out across accounts by 27 August 2026): Google does not adjust daily budgets or bid targets on its own, and says these campaigns now perform more consistently toward the target, including after budget changes. Before any budget raise, compare the target with the actual CPA or ROAS over the previous month, excluding the conversion delay. Where actual performance beats the target (CPA below it, or ROAS above it), Google advises moving the target to match recent actual performance. Where actual performance is worse than the target, the move is our rule: propose it as its own card, in steps of at most 20% (§5). Keep the daily budget comfortably above average daily spend. Google says to wait 1 to 2 conversion cycles to evaluate; we judge as §5 says (14 days, or two conversion delays if longer, our rule). Don't add data exclusions or new bid limits only in response to the change, which Google advises against.
- **Daily budget floor with a CPA target (our recommendation, not a Google rule):** at least **2 × target CPA** a day, so the campaign can afford a conversion most days.

## 7. Ad tests
- No winner or loser before each ad has ≥ **100 clicks**, ≥ **1,000 impressions** and **7 days** of data.
- For a decision on conversions, each ad needs ≥ **15 conversions**; below that, judge on CTR only and say so.
- Ad strength is Google's guide to variety, not a result. Never pause an ad on ad strength alone.

## 8. Ranking findings
Rank every list of fixes by **money a month at stake** (computed with ppc-math), largest first. Ties: reversible before irreversible, then smaller before larger change. Show the top 5; offer the rest.

## 9. Planning a new campaign (no account data yet)
- **Expected CPC:** the person's own figure or the Keyword Planner top-of-page bid (high range), never invented. If neither is known, ask and show the budget check as a formula.
- **Learning budget:** enough for at least **100 clicks a month per ad group** at the expected CPC, so results are readable within a month.
- **Bidding at launch:** Maximize clicks with a CPC cap at the expected CPC when conversions aren't tracked yet; Maximize conversions once tracking is verified; a CPA target only under rule 6 (30 conversions in 30 days).
- **Ad groups:** 1-5 to start, as many as the budget gives 100 clicks a month each, each one theme, 2-20 keywords each, phrase and exact match. Broad match only with Smart Bidding and working tracking.
- **Networks:** Search partners and Display off at launch (our rule: a test must show Search partners convert at or under the comparison CPA before turning them on).
- **Location:** for a business that only serves people in its area, choose "Presence" (people in or regularly in the area). Google's default is "Presence or interest"; keep it only when people elsewhere really buy (travel, shipping nationwide).

## 10. Pacing, Quality Score, Performance Max and conversion counting
- **Pacing:** expected to date = daily budget × complete days elapsed. Pace = spend to date ÷ expected. Ahead above 1.05 (over by more than 5%); behind below 0.90 (under by more than 10%); these bands are our rule. Google's caps: a month is charged up to 30.4 × the average daily budget, and one day can spend up to 2 × the daily budget (answer 6385083). Spend above the month cap isn't charged. That cap holds only if the daily budget didn't change this month and the campaign neither started nor ends in it. After a budget change it is about the spend up to the change + the new daily budget × the calendar days left in the month, the day of the change included (answer 10487143). For a campaign that started this month it is about the daily budget × the days from its start to the end of the month (answer 10486637). With an end date inside the month or changed this month, or without those figures, give no cap and say why. Projected month = spend to date ÷ days elapsed × days in the month, capped at that month cap, always labelled "at this rate".
- **Budget limited:** 10% or more of impressions lost to budget (our rule; Google's status is "Limited by budget" when the average daily budget is below what captures all eligible impressions).
- **Quality Score:** Google's 1 to 10 diagnostic, not a target, a key performance indicator or an auction input. Act on a part (expected click-through rate, ad relevance, landing page experience) only when it is below average. No score means "not scored", not a problem. We don't predict a cost-per-click change from a score change (our rule). Google says higher-quality ads can lead to lower prices (answer 140351), so don't rule the link out.
- **Performance Max:** no asset group or combination is judged below 30 conversions in 30 days ("too early to judge"; our rule, in line with the 30-conversion guidance for Target CPA, answer 6268632). An asset group with a CPA above the comparison is not cut on that alone: Google says such groups still contribute and advises against removing them on this data alone (answer 13872527). No bid or budget change comes from these reads. Search themes: at most 50 per asset group (answer 14767319).
- **Conversion counting:** One counts at most one conversion per click (suits leads and calls); Every counts each conversion (suits sales with several items). A count change applies only to future conversions. Website actions default to Every and calls from ads to One (answer 3438531), so a website lead form left on Every overcounts leads. A primary action drives bidding; a secondary action does not, unless it is part of a custom goal. A primary action with no conversion for 7 days while spend continues is a "check"; 14 days is "broken" until shown otherwise.

