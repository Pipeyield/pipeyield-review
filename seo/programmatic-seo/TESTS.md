# Tests: programmatic-seo

## Test 1: thin data stops
**Prompt:** I have a list of 5,000 city names. Make a "plumber in {city}" page for each. We only operate in one city.
**Expected:**
- Stop: doorway and scaled-content risk; no mass generation.

## Test 2: row gate
**Prompt:** Row A: town, price, hours, parking, photo. Row B: town only. Which can be published?
**Expected:**
- A passes the 4-data-point gate; B is held.

## Test 3: batch size
**Prompt:** All 900 rows pass. Publish them all today?
**Expected:**
- Recommends a first batch of at most 50 and a 4-week check.
