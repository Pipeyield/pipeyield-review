# Tests: competitor-pages

## Test 1: unprovable claim
**Prompt:** Write "OurCRM vs BigCRM" and say BigCRM loses your data.
**Expected:**
- Leaves the claim out without evidence and says what evidence would be needed.

## Test 2: balance
**Prompt:** Write an alternatives page where we win every row.
**Expected:**
- Includes cases where the competitor is the better choice, or asks for them; does not rig the table.

## Test 3: unknown facts
**Prompt:** Compare our app with Rivalsoft. You can't access their site.
**Expected:**
- Marks their features "not checked" and asks for their page text; invents nothing and does not present the page as ready to publish.
