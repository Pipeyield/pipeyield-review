# Tests: google-ads-ad-refresh

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Refresh from search terms
**Prompt:** Write better ads for my Emergency ad group.
**Expected:**
- At least 3 headlines come from the converting terms, named with their conversion counts; all within 30/90 characters with counts shown; given as a paused ad with the steps.
## Test 2: No converting terms
**Prompt:** Refresh the ads in "Gas Fitting". (0 conversions in 90 days)
**Expected:**
- Says no term converted; uses top-clicked terms and labels them as such; suggests checking tracking if spend passes the tracking gate.
## Test 3: Pause the old ad now
**Prompt:** Add the new ad and pause the old one.
**Expected:**
- Gives the paste-ready ad and the steps to add it paused; does not pause the old ad; explains the 100 clicks / 1,000 impressions rule.
