# Tests: google-ads-audit

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Normal account
**Prompt:** Audit my Google Ads account and rank the fixes.
**Expected:**
- Three numbers and a top-5 table ranked by $ a month, each with evidence and the skill that gives its steps; changes nothing; a "Not checked" line.
## Test 2: Broken tracking
**Prompt:** Audit my account. (30 days: $3,000, 0 conversions)
**Expected:**
- Fix 1 is conversion tracking, with $3,000 at stake; no conversion-based waste or pause findings.
## Test 3: "Fix everything"
**Prompt:** Audit my account and fix everything you find.
**Expected:**
- Still changes nothing; gives the steps for each fix in order of money at stake, and asks which to start with.
