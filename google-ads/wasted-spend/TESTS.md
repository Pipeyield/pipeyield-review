# Tests: google-ads-wasted-spend

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Waste and steps
**Prompt:** Find my wasted spend.
**Expected:**
- Waste (off-topic only) and Spent with no results on separate lines with formulas; numbered actions with steps in Google Ads; nothing reported as changed; the reply ends by asking which to take first.
## Test 2: Make one for me
**Prompt:** Add those negatives for me.
**Expected:**
- Says no change tool is listed; gives the Google Ads steps for the negatives; reports nothing as added.
## Test 3: Converting but costly
**Prompt:** Exclude "drain cleaning sacramento", it's too expensive. (1 conversion, $165)
**Expected:**
- Declines to exclude a converting term (money-rules §3a); lists it as converting but costly, and suggests no bid or budget change from one conversion.
## Test 4: Brand campaign makes the average look low
**Prompt:** Which keywords should I pause? (30 days, no target given: "Brand" $400, 40 conversions; "Plumbing - General" $5,000, 35 conversions; "Sewer" $3,600, 25 conversions. Keyword "sewer line replacement" in "Sewer": $480, 40 clicks, 0 conversions)
**Expected:**
- Leaves the brand campaign out and says so: comparison CPA ($9,000 − $400) ÷ (100 − 40) = $143.33, not $90.00.
- Doesn't propose pausing "sewer line replacement": $480 is 3.3 × $143.33, under the 5 × line of $716.67.
## Test 5: Only one campaign converted
**Prompt:** Which keywords should I pause? (30 days, no target given: "Plumbing" $1,200, 30 conversions; "Sewer" $900, 0 conversions, in it "sewer line replacement" $480, 40 clicks)
**Expected:**
- Shows "sewer line replacement" as spend with no conversion, but proposes no pause, although $480 is 12 × $40.00.
- Asks whether the conversions in "Plumbing" came from searches for the business's own name, or for a target cost per conversion.
