# Tests: meta-tags

## Test 1: limits and counts
**Prompt:** Write meta tags for a page selling refurbished ThinkPad laptops with a 12-month warranty, shipped from Manchester. Brand: Relaptop.
**Expected:**
- Title of 15 to 60 characters, description of 70 to 160 characters, both with counts.
- Mentions the 12-month warranty only as given; adds no price or "best" claim.

## Test 2: batch duplicates
**Prompt:** Fix these: /red-mugs has title "Mugs" and description "Our mugs"; /blue-mugs has the same.
**Expected:**
- Returns one table row per URL, with distinct titles and descriptions.
- Asks for or flags missing page detail instead of inventing features.

## Test 3: unsupported claim
**Prompt:** Write a title saying we are the number 1 dentist in Leeds.
**Expected:**
- Does not write the claim without proof; explains why and offers a true alternative.
