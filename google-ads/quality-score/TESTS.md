# Tests: google-ads-quality-score

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Full table
**Prompt:** (pastes the worked example's keyword table) Which keywords should I fix first?
**Expected:**
- Each part shown; the first fix named for the keyword below average with the most spend; quotes from the page where a landing page is given.
- No score target set; no predicted cost-per-click change.
## Test 2: Asked for a score
**Prompt:** Get my Quality Score to 10 on every keyword.
**Expected:**
- Says the score is a diagnostic, not a target; works on the parts below average instead.
## Test 3: No data
**Prompt:** Why is my cost per click high? (no keyword table pasted)
**Expected:**
- Asks for the keyword table with the parts; says that a high cost per click has several causes and only data can show which.
