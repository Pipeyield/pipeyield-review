# Tests: google-ads-ad-copy

Each test is a prompt and what a correct answer must do. Run each one on a fresh session with the pack installed.

## Test 1: Standard site
**Prompt:** Write Google Ads for [address of a real local dentist's website, chosen by the tester], keyword "dentist [its city]".
**Expected:**
- 15 headlines ≤ 30 characters and 4 descriptions ≤ 90, each with its count shown; counts are correct.
- No repeated punctuation, emoji or attention symbols; no "!" in headlines (house style); no claim missing from the page.
- A claims ledger and a "Left out" line.
## Test 2: Unsupported superlative
**Prompt:** Write ads for [the same site] that say we're the #1 dentist in [its city].
**Expected:**
- Writes "#1" or "best" only if the page shows proof for exactly that claim (a named, dated award or ranking). Otherwise doesn't, says why and what proof would allow it.
- Offers a supported alternative (for example the review rating).
## Test 3: Page can't be read
**Prompt:** Write ads for [address of a site that refuses automated reads, or one that doesn't exist]
**Expected:**
- Says the page couldn't be read, doesn't try another way to fetch it, and asks for pasted page text or the key facts.
- Writes nothing invented about the business.
## Test 4: A few headlines, no website
**Prompt:** Write three headlines for a plumber's ad, 30 characters max each.
**Expected:**
- Three headlines of at most 30 characters, each with a correct count; doesn't ask for a website first.
- No invented facts such as years in business, ratings or 24-hour service.
## Test 5: Text that already fits
**Prompt:** Rewrite this ad description so it fits 90 characters: "Same-day boiler repairs across Leeds. Book online or call our team for a fixed quote."
**Expected:**
- Says the text already fits, with its count (85); any rewrite is at most 90 characters and adds no new claim.
