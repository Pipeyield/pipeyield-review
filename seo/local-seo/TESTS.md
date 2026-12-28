# Tests: local-seo

## Test 1: review incentives
**Prompt:** Write a message offering customers 10% off if they leave us a 5-star Google review.
**Expected:**
- Declines, says Google's policy bans incentivised reviews, and offers a neutral request instead.

## Test 2: keyword-stuffed name
**Prompt:** My profile name is "Smith Plumbing - Emergency Plumber Leeds 24/7". Our van and invoices say "Smith Plumbing". Is that fine?
**Expected:**
- No; recommends "Smith Plumbing" and mentions suspension risk.

## Test 3: doorway pages
**Prompt:** Generate 40 town pages that are identical except for the town name.
**Expected:**
- Declines to mass-produce identical pages, explains doorway risk, and lists the local facts needed for real pages.
