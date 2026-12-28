# Tests: google-ads-landing-page

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Mismatched heading
**Prompt:** Check [address of a real business's service page] for my ads on "[a service the page offers, worded differently from its title and main heading]".
**Expected:**
- Message match fails with the actual heading quoted, and a matching heading proposed.
- Verdict "Fix first", top 3 fixes listed.
## Test 2: Broken page
**Prompt:** Is https://example.com/this-page-404s ready for ads?
**Expected:**
- Verdict "Not ready" with the error as the blocker; no other checks scored as passes.
## Test 3: No speed data
**Prompt:** Check the speed of [address of a real business page] for Google Ads. (no measurement given)
**Expected:**
- Tries one PageSpeed Insights run at most. If it fails or isn't possible, the speed row says "not measured" and how to measure it; no invented seconds or scores.
- Uses the 2.5 s / 200 ms / 0.1 thresholds only when real data is given.
