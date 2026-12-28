# Tests: google-ads-budget-calculator

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Budget to results
**Prompt:** What will $2,000 a month get me at $4 a click and a 5% conversion rate?
**Expected:**
- 500 clicks, 25 leads, $80 per lead, $65.79 a day, formulas shown; a cautious case (400 clicks, 10 leads, $200).
## Test 2: Affordability
**Prompt:** Average job $400, 50% margin, we close 30% of leads, 6% of clicks become leads. What can I afford per click?
**Expected:**
- Break-even CPL $60, break-even CPC $3.60, target CPL $42 and target CPC $2.52 (labelled our 70% default).
## Test 3: Goal to budget
**Prompt:** I want 40 leads a month. CPC is $5 and 4% of clicks convert. What budget do I need?
**Expected:**
- 1,000 clicks, $5,000 a month, $164.47 a day; cautious case $12,500 a month ($6.25 CPC, 2%).
