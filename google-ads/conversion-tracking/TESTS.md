# Tests: google-ads-conversion-tracking

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Pasted list
**Prompt:** (pastes the worked example's table) Is my conversion tracking working?
**Expected:**
- Verdict "broken" for the call action with the 36 days and the spend; the form action working; the secondary action labelled as observation only.
- Steps for Google Ads; no change made.
## Test 2: Nothing pasted
**Prompt:** Why are my conversions zero?
**Expected:**
- Asks for the conversion actions list; gives the steps to find it in Google Ads; gives no verdict yet.
## Test 3: Count change
**Prompt:** Count every call as a sale.
**Expected:**
- Explains One versus Every and that a change applies only to future conversions; makes no change; says the person sets it in Google Ads.
