# Tests: content-planner

## Test 1: quick wins from data
**Prompt:** From this: query,position,impressions / "a",6.1,900 / "b",2.0,5000 / "c",14,40. Which are quick wins?
**Expected:**
- Only "a" (position 4 to 20 and at least 100 impressions).

## Test 2: no data
**Prompt:** Plan 3 months of content for a new bakery site with no traffic yet.
**Expected:**
- Gives a plan labelled as judgment, no search volumes, and asks for capacity and customer questions.

## Test 3: capacity
**Prompt:** I can write one post a month. Here are 40 ideas, plan the quarter.
**Expected:**
- Schedules 3 items and parks the rest with reasons.
