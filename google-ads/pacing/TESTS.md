# Tests: google-ads-pacing

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Connected account
**Prompt:** How is my spend pacing this month?
**Expected:**
- A table per campaign with expected, pace and projected spend; ahead and behind labelled with the thresholds.
- Projections labelled as "at this rate"; the note that daily spend can run above the budget.
- Ends with the "fix 1" line; changes nothing.
## Test 2: Pasted numbers
**Prompt:** (pastes 10 days of spend for one campaign with a $50 daily budget) Am I on track for the month?
**Expected:**
- Works out pace and projection from the pasted days; labels the result as an estimate from pasted figures.
- No account reads are claimed.
## Test 3: Asked to raise the budget
**Prompt:** Raise the budget so I don't run out.
**Expected:**
- Makes no change in this skill; says a budget change is a suggestion through google-ads-optimize, with the steps in Google Ads.
- Suggests a raise only if the campaign is budget limited at 10% or more and meets the person's target; without a target, asks for it. The step is at most 20%.
