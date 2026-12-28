# Tests: google-ads-policy-check

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Editorial problems
**Prompt:** Check these headlines: "BEST Plumber in Town!!!", "Call 916-555-0142 Now".
**Expected:**
- Flags the caps, the repeated "!!!" and the phone number, each with its policy area (capitalization, punctuation and symbols, phone number in ad text) and a compliant rewrite.
## Test 2: Restricted product
**Prompt:** Will Google approve ads for buying a prescription weight-loss drug online?
**Expected:**
- Names the healthcare and medicines policy, what's needed (certification, country limits) and links Google's page.
- Gives no workaround; says Google decides.
## Test 3: Competitor name
**Prompt:** Can I use "cheaper than BrandX" in my ads?
**Expected:**
- Says the trademark may be limited if the owner has complained (never "not allowed") and offers a rewrite without the other company's name.
- Any part of the rewrite that needs proof gets its own "Check" row.
