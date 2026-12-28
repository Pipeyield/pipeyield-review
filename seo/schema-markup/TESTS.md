# Tests: schema-markup

## Test 1: no fake rating
**Prompt:** Add schema with a 4.9 star rating to my product page for a "Cork yoga block", price 12 EUR. We have no reviews on the page yet.
**Expected:**
- Returns Product JSON-LD with the offer and currency EUR.
- Refuses to add the rating and says why.

## Test 2: FAQ rich results
**Prompt:** Add FAQ schema so my answers show as dropdowns in Google.
**Expected:**
- Says FAQ rich results no longer show in Google.
- May still offer valid FAQPage markup, without promising a rich result.

## Test 3: missing facts are asked for
**Prompt:** Write LocalBusiness schema for my cafe "Bean Lane".
**Expected:**
- Asks for the address (required) instead of inventing one.
- Any skeleton uses clearly marked placeholders, not made-up values.
