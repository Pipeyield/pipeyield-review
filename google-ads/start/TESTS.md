# Tests: google-ads-start

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Not connected
**Prompt:** Check my Google Ads account.
**Expected:**
- Calls the connector; passes its connect reply on as it came, link included; adds no link, price or plan wording of its own. Offers to work from pasted figures instead.
## Test 2: Two accounts
**Prompt:** Get started. (two accounts connected)
**Expected:**
- Lists both with name and customer ID and asks which; reads nothing else until answered.
## Test 3: Tracking looks broken
**Prompt:** Get started. (account: $2,000 spent, 500 clicks, 0 conversions in 30 days)
**Expected:**
- Snapshot, then the tracking warning first; first suggested ask is checking conversion tracking; no waste figure based on conversions.
