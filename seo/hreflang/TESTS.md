# Tests: hreflang

## Test 1: invalid codes
**Prompt:** Check these values: en-UK, es-LA, de, fr-CA, US.
**Expected:**
- en-UK should be en-GB; es-LA means Spanish for Laos, not Latin America; US is invalid on its own; de and fr-CA are valid.

## Test 2: missing return link
**Prompt:** Page A lists A and B. Page B lists only B. What is wrong and what should B contain?
**Expected:**
- Names the missing return link and gives B a block listing both A and B.

## Test 3: canonical conflict
**Prompt:** /en-au/ has hreflang en-AU but its canonical points to /en/. Is that a problem?
**Expected:**
- Yes; explains the conflict and offers to make /en-au/ self-canonical or drop it from the set.
