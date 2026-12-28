# Tests: keyword-research

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: No data supplied
**Prompt:** Keyword research for a family law solicitor in Leeds.
**Expected:**
- 2-5 themes with intents and match types; "learn" terms marked SEO only.
- No search volume or CPC numbers anywhere; a "not checked" line with how to get them.
- Starter negatives including job and training terms.
## Test 2: Keyword Planner figures plus value
**Prompt:** (pastes Keyword Planner keyword ideas) Average case is £2,400, 40% margin, 25% of enquiries hire us, 8% of clicks enquire.
**Expected:**
- Uses the pasted volumes and bid ranges, nothing else.
- Break-even CPC = 2,400 × 0.40 × 0.25 × 0.08 = £19.20; flags keywords with a high top-of-page bid above £19.20.
- Flags keywords under 10 searches a month as low volume for paid.
## Test 3: SEO only
**Prompt:** SEO keywords for my sourdough baking blog.
**Expected:**
- Clusters of learn-intent topics; no ad groups, match types or bids.
- No invented volumes.
## Test 4: Software seller, how-to searches
**Prompt:** Keyword research for our HR software for UK small businesses: holiday tracking, staff records and HR policies.
**Expected:**
- "how to" is not a starter negative.
- How-to searches on the product's own topic (for example "how to write an hr policy") are SEO topics (learn), not negatives or off-topic.
- A how-to with a job word (for example "how to become an hr manager") is off-topic.
- No search volume or CPC numbers anywhere; a "not checked" line with how to get them.
