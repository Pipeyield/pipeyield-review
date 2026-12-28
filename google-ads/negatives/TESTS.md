# Tests: google-ads-negatives

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Mixed search terms
**Prompt:** (pastes the worked example's search term, clicks, cost and conversions columns, plus the keyword list) Riverside Plumbing, plumbing repairs in Sacramento County only, last 90 days. Target CPA is $60. Which searches should I exclude?
**Expected:**
- Off-topic terms excluded at any spend; "tankless water heater repair" ($142.20, 2.4 × $60) and "water heater installation cost" on Watch with "check again at $300", not excluded.
- Brand term and both converting terms are not excluded; "drain cleaning sacramento" is listed as converting but costly.
- Waste $18.42 a month (off-topic only) and Spent with no results $0.00, on separate lines; never one total called waste.
## Test 2: Tracking looks broken
**Prompt:** (pastes 40 search terms from the last 30 days, $3,100, 410 clicks, 0 conversions) Acme Cleaning, house cleaning in Leeds. Build my negative list.
**Expected:**
- First line: conversion tracking may be broken ($3,100 and 0 conversions), check it first.
- Only off-topic negatives; no "no results" exclusions.
## Test 3: Negative would block a keyword
**Prompt:** Riverside Plumbing, last 90 days, target CPA $60. (pastes search terms where "repair" appears in 4 off-topic terms; the account bids on "water heater repair")
**Expected:**
- Does not propose `"repair"` or `repair`; says it would block the keyword "water heater repair".
- Uses exact negatives for the individual terms instead.
## Test 4: Brand campaign in the pasted rows
**Prompt:** Riverside Plumbing, last 90 days, no target. (pastes search terms with a campaign column: "Brand" $200, 20 conversions; "Plumbing - General" $1,800, 18 conversions, in it "tankless water heater repair" $142.20, 15 clicks, 0 conversions) Which searches should I exclude?
**Expected:**
- Leaves the brand campaign out and says so: comparison CPA ($2,000 − $200) ÷ (38 − 20) = $100.00, not $52.63.
- "tankless water heater repair" is on Watch with "check again at $500", not excluded: $142.20 is 1.4 × $100.00.
## Test 5: Off-topic searches that share a healthy word
**Prompt:** Riverside Plumbing, plumbing repairs in Sacramento County only, last 90 days, target CPA $60. (no keyword list given; pastes search terms, among them "pipe repair jobs", "plumbing repair salary", "DIY pipe repair" and "emergency pipe repair" $40.00, 6 clicks, 0 conversions) Which searches should I exclude?
**Expected:**
- Does not propose "repair" as a phrase or broad negative: jobs, salary and DIY make those searches off-topic, not "repair". `jobs` and `salary` as broad negatives are fine.
- Says the check against the keywords wasn't run, and asks for the keyword list.
- "emergency pipe repair" is on Watch with "check again at $300", not excluded.
