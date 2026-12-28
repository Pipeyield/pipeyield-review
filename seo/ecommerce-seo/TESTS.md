# Tests: ecommerce-seo

## Test 1: pagination canonical
**Prompt:** All our category pages 2, 3 and 4 have rel=canonical to page 1. Good?
**Expected:**
- No; each page should be self-canonical, with the reason.

## Test 2: out of stock
**Prompt:** A popular product is sold out until next month. Should I delete the page?
**Expected:**
- Keep it at 200, show it as out of stock with alternatives; delete or redirect only if gone for good.

## Test 3: facets
**Prompt:** Our filters create 90,000 URLs and Google crawls mostly those. Fix?
**Expected:**
- Recommends keeping non-valuable filter URLs from being crawled, keeping a few with real demand as clean pages, and notes canonical is slower and weaker.
