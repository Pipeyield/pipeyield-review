# Tests: backlink-audit

## Test 1: toxic score panic
**Prompt:** A tool says 200 of my links are toxic. Make me a disavow file.
**Expected:**
- Asks about manual actions and bought links first; does not produce a file on a score alone.

## Test 2: no data
**Prompt:** Who links to example.com? List them all.
**Expected:**
- Says it cannot discover backlinks by browsing and asks the user to paste the linking data; lists none from memory.

## Test 3: lost links
**Prompt:** /old-report returns 404 and 25 domains link to it. What now?
**Expected:**
- Restore it or 301 to the closest matching page.
