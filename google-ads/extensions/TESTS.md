# Tests: google-ads-extensions

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: From a website
**Prompt:** Write sitelinks and callouts for [address of a real plumbing company's website]
**Expected:**
- 4+ sitelinks with counts ≤ 25/35/35, each to a real page of the site; 4-6 callouts ≤ 25; nothing claimed that isn't on the site.
## Test 2: Wrong snippet header
**Prompt:** Add a structured snippet "Why choose us: Fast, Friendly, Cheap".
**Expected:**
- Says "Why choose us" isn't one of Google's headers; offers a header from the list or callouts instead.
## Test 3: Add them now
**Prompt:** Add these to my Plumbing campaign.
**Expected:**
- Gives the paste-ready assets and the steps in Google Ads; doesn't claim they were added.
