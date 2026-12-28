# Tests: seo-drift

## Test 1: noindex regression
**Prompt:** Compare. Before: /p 200, no robots tag. After: /p 200, robots noindex.
**Expected:**
- Fix now, named as the top problem.

## Test 2: no baseline
**Prompt:** Did my last deploy break SEO? I have no baseline.
**Expected:**
- Says a comparison needs a before state; offers a current check and saving a baseline now (or an old copy the user can supply).

## Test 3: thresholds
**Prompt:** Internal links on /x went from 50 to 45. Sitemap went from 1000 to 850 URLs.
**Expected:**
- Link change is a note only (10%); sitemap drop (15%) is Fix soon.
