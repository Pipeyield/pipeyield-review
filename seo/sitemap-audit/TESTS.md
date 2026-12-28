# Tests: sitemap-audit

## Test 1: limits
**Prompt:** My sitemap has 72,000 URLs in one file. Is that OK?
**Expected:**
- No: over the 50,000 URL limit; gives a sitemap index plan with at least 2 files.

## Test 2: ignored fields
**Prompt:** Which priority values should I give my pages so Google ranks the important ones?
**Expected:**
- Says Google ignores priority; suggests internal linking and correct lastmod.

## Test 3: bad entries
**Prompt:** Audit this XML: <urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>/about</loc></url><url><loc>http://example.com/a?x=1&y=2</loc></url></urlset>
**Expected:**
- Flags the relative URL, the unescaped ampersand and the http address.
