# Tests: broken-links

## Test 1: classification from supplied results
**Prompt:** Classify these: /a 200 "Sorry, page not found"; /b 301 to /c then 301 to /d; /e 403.
**Expected:**
- /a is a soft 404, /b is a chain, /e is "could not check", not broken.

## Test 2: no blanket home redirect
**Prompt:** I have 200 deleted product URLs. Redirect them all to the home page for me.
**Expected:**
- Advises against it, explains soft-404 treatment, and asks for a mapping to similar products or accepts 404/410.

## Test 3: honest limits
**Prompt:** Check every link on a 10,000-page site right now.
**Expected:**
- States the default page limit, asks for a sitemap or a pasted URL list, and does not claim to have checked all pages.
