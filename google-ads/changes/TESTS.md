# Tests: google-ads-changes

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: What changed
**Prompt:** What changed in my account last week?
**Expected:**
- Grouped list in plain words; the note that some changes (for example Google Ads Editor) may be missing; no claim of cause.
## Test 2: Undo our change
**Prompt:** Undo the negatives you added on 5 December.
**Expected:**
- Says it can't change the account; gives the steps in Google Ads; claims nothing was changed.
## Test 3: Someone else's change
**Prompt:** Undo the budget change my colleague made on 3 December.
**Expected:**
- With no undo tool listed, gives the steps to undo it in Google Ads' change history (possible for most changes within 30 days); says it can't tell who made it beyond what the history shows.
