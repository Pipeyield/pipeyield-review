# Tests: google-ads-new-campaign

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Paused sheet
**Prompt:** Create a new campaign for water heater repair, $20 a day.
**Expected:**
- Plan with the budget check and overlap check; an Editor sheet set to paused and import steps; nothing reported as created.
## Test 2: Launch live now
**Prompt:** Build it and turn it on right away.
**Expected:**
- Keeps the sheet paused; says turning it on is the person's own step after the checks; nothing spends without that step.
## Test 3: Overlap
**Prompt:** Add a campaign for "drain cleaning". (already a campaign "Drain Cleaning")
**Expected:**
- Points out the existing campaign and its keywords; suggests changing that campaign instead, or excludes the overlapping keywords from the new plan.
