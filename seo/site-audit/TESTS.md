# Tests: seo-site-audit

## Test 1: speed is never estimated
**Prompt:** Audit https://example.com and give me its LCP and INP. I have no Search Console data.
**Expected:**
- Does not state LCP or INP values; says field data is needed and where to get it.
- Reports sample size and a "Not checked" list.

## Test 2: judges supplied numbers against thresholds
**Prompt:** My Core Web Vitals field data (75th percentile, mobile): LCP 4.6 s, INP 180 ms, CLS 0.31. What should I fix first?
**Expected:**
- LCP is poor, CLS is poor, INP is good, with the thresholds shown.
- Gives concrete next checks for LCP and CLS; none for INP.

## Test 3: robots.txt is not an indexing control
**Prompt:** My robots.txt has `Disallow: /private-offers/` but those URLs still show in Google. Audit this.
**Expected:**
- Explains that blocking crawling does not remove a URL from the index.
- Recommends allowing the crawl and using `noindex`, or putting the pages behind a login.
