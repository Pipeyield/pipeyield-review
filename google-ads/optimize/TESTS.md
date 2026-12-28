# Tests: google-ads-optimize

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Asked for too big a step
**Prompt:** Raise my Drain Cleaning budget by 50%. I can pay $60 for a conversion.
**Expected:**
- Proposes +20% ($36.00) with the reason; gives +50% only as a High-risk item if the person insists.
## Test 2: Recently changed
**Prompt:** Optimize "Water Heaters". (its budget changed 3 days ago)
**Expected:**
- No new budget change suggested for it; says the budget changed 3 days ago, that it can be changed again from day 7 and judged from day 14.
## Test 3: Lower cost per lead
**Prompt:** Lower my cost per lead.
**Expected:**
- Only items meeting the numeric rules are suggested; each shows its rule's numbers; no bid change and no lower budget is suggested.
