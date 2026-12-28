# Google Ads math

Every number a skill shows is either read from the account or a file, or worked out with one of these formulas. Show the formula's inputs next to any computed number, so the person can check it.

## Basic rates
| Name | Formula |
|---|---|
| Click-through rate (CTR) | clicks ÷ impressions |
| Cost per click (CPC) | cost ÷ clicks |
| Conversion rate (CVR) | conversions ÷ clicks |
| Cost per conversion / per lead (CPA, CPL) | cost ÷ conversions = CPC ÷ CVR |
| Return on ad spend (ROAS) | conversion value ÷ cost |

Totals first, rates second: a blended CPA is total cost ÷ total conversions, never an average of campaign CPAs.

## Periods
- Monthly from daily: daily × 30.4 (the figure Google uses for a daily budget's monthly charge limit).
- Monthly from a window: amount in window × 30.42 ÷ days in window (an average month, about 365 ÷ 12; [money-rules.md](money-rules.md) §3c). Not the 30.4 above, which is Google's charge limit.
- Compare like with like: two periods of the same length, and weekdays matched when the business is weekday-driven.

## From budget to results (planning)
| Output | Formula |
|---|---|
| Clicks a month | monthly budget ÷ CPC |
| Leads a month | clicks × CVR |
| Customers a month | leads × close rate |
| Cost per customer | monthly budget ÷ customers |

## What the business can afford
| Output | Formula |
|---|---|
| Profit per customer | average sale × gross margin (or lifetime value × margin, if the person gives it) |
| Break-even cost per lead | profit per customer × close rate |
| Break-even CPC | break-even cost per lead × CVR |
| Target cost per lead (default) | 70% of break-even, unless the person gives their own target. Say it's our default. |

## Is a zero-conversion result real or bad luck?
If an item converted at the comparison rate (the comparison CPA, [money-rules.md](money-rules.md) §2), the expected conversions for its spend are spend ÷ CPA. The chance of still seeing zero conversions by luck alone is:

**P(zero by luck) = e^(−spend ÷ CPA)**

| Spend with 0 conversions | Chance it's just luck |
|---|---|
| 0.5 × CPA | 61% |
| 1 × CPA | 37% |
| 2 × CPA | 14% |
| 3 × CPA | 5% |
| 5 × CPA | 0.7% |

The waste thresholds in [money-rules.md](money-rules.md) come from this table.

Clicks needed to expect at least one conversion with 95% confidence at conversion rate p: about 3 ÷ p (300 clicks at 1%, 60 at 5%).

## Budget-limited campaigns
- Extra clicks if the budget were not limiting (upper bound) ≈ clicks × (impression share lost to budget ÷ search impression share). Call it an upper bound: the extra traffic is often weaker.
- Monthly cost of a daily budget change = (new daily − old daily) × 30.4.

## Rounding and currency
- Money: the account's currency, two decimals. Ranking columns headed "$ a month" may show whole units.
- Rates: one decimal place for percentages.
- Never convert currency. If two accounts use different currencies, keep them apart.
