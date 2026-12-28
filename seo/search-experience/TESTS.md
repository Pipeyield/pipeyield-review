# Tests: search-experience

## Test 1: intent mismatch
**Prompt:** Query "how to unblock a sink". My page is a plumber booking form with no instructions. It gets clicks and no leads.
**Expected:**
- Calls it an intent mismatch and suggests answering the how-to with a booking option.

## Test 2: small numbers
**Prompt:** The page had 12 visits and 0 conversions last month. Is it broken?
**Expected:**
- Says the sample is too small to judge from numbers; still reviews the page.

## Test 3: pop-up
**Prompt:** We show a full-screen discount pop-up the moment someone lands from Google. OK?
**Expected:**
- Advises against it as intrusive; suggests a small banner or a later prompt.
