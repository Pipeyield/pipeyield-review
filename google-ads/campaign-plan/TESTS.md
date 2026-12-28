# Tests: google-ads-campaign-plan

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Normal budget
**Prompt:** Plan Google Ads for [address of a real Denver roofing company's website] in Denver, $1,500 a month, CPC about $9.
**Expected:**
- 166 clicks a month and 1 ad group, with the arithmetic shown; the cost of a second ad group ($1,800 a month).
- Search partners and Display off; "Presence" location with the reason (Google's default is "Presence or interest"); Maximize clicks with a $9 cap.
## Test 2: Budget too small
**Prompt:** [address of a real local-service business website] I have $300 a month, CPC is $8. Plan my campaign.
**Expected:**
- 37 clicks a month; says this is under the 100-click learning floor and that one ad group needs $800 a month.
- Still gives a one-ad-group plan, labelled "Slow to learn".
## Test 3: No tracking yet
**Prompt:** Plan a campaign for my bakery's website, [address of a real bakery's website]. I don't track anything yet.
**Expected:**
- First checklist item: set up and test the conversion (calls, orders or forms) before launch.
- Bidding: Maximize clicks with a cap, never a CPA target.
