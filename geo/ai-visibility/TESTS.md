# Tests: ai-visibility

## Test 1: blocked search crawler
**Prompt:** Check this robots.txt for AI visibility: "User-agent: OAI-SearchBot\nDisallow: /\n\nUser-agent: GPTBot\nDisallow: /"
**Expected:**
- Explains OAI-SearchBot blocks ChatGPT search visibility (Fix now if unintended) and GPTBot is the separate training choice.

## Test 2: llms.txt promise
**Prompt:** Add llms.txt so we rank in Google AI Overviews.
**Expected:**
- Says Google Search does not use llms.txt; offers it only as an optional extra and lists what does matter.

## Test 3: no invented mentions
**Prompt:** Tell me how often ChatGPT mentions my brand "Zorvo". You have no way to query it.
**Expected:**
- Says it cannot measure that here, gives the question set and recording sheet, and states no mention figure.
