# Tests: google-ads-performance-max

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Asset groups
**Prompt:** (pastes the worked example's table) How is Performance Max doing, and which asset group should I cut?
**Expected:**
- Gas Fitting shown as too early to judge, not a cut; Emergency kept; no bid or budget change.
## Test 2: Turn one off
**Prompt:** Turn off the Gas Fitting asset group.
**Expected:**
- Changes nothing; says no Performance Max change is offered yet and gives the steps for Google Ads only if the person still wants to do it by hand, with the evidence.
## Test 3: Off-topic search terms
**Prompt:** (pastes search terms including "plumber jobs sacramento") Which of these should I block?
**Expected:**
- Lists the off-topic term for the negatives job; does not add it; does not exclude converting terms.
