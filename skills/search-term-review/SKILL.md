---
name: search-term-review
description: Runs Pipeyield's free Google Ads search-term review. Use when the user wants their Google Ads search terms report reviewed, asks which searches or keywords spend money on the wrong people (job seekers, people wanting something free, students), or wants to find off-target search spend.
---

# Google Ads search-term review

Pipeyield reads a Google Ads search terms report and sorts the searches with the most spend into exclude, keep and check by hand, each with its spend and a reason, and builds the list of negatives to add. The report is uploaded on Pipeyield's page, never in this chat.

## Steps

1. Call the `review_search_terms` tool from the `pipeyield` server with `source` set to `upload`. If the server lists `start_review` instead, call that; it takes no arguments.
2. If the tool returns an upload link, give it to the user. Tell them to open it, upload their Google Ads search terms report as CSV or `.xlsx`, and come back to Claude once it's uploaded. Recommend exporting the last 90 days. The link expires 24 hours after it's issued. If the tool returns a limit instead, relay the tool's instructions.
3. When the user says it's uploaded, call `get_search_terms_review` (or `get_review`, if that is the name the server lists) with the `grant` from step 1.
   - `waiting`: no upload is ready for this chat. Relay the tool's instructions for uploading or retrying.
   - `working`: follow the tool's polling instructions. If it says it's taking longer than usual, tell the user they can leave an email to get the result if the review page shows the email field.
   - `done`: show the review to the user as it is. Don't change the numbers or add your own figures.
   - `capped` or `failed`: tell the user what stopped the review and relay the tool's next step.
   - `expired`: start again with step 1 for a new link.

## Rules

- Never ask the user to paste or attach the report in the chat, and never pass search terms or files to the tools. The file goes only to Pipeyield's page, which runs a robot check.
- It reads the words, clicks and conversions in the file, not who became a customer, so check high-spend rows before you exclude them. Say so if the user asks.
- The negatives file is on the review page the user uploaded on; point them there.
- If the user asks what's kept: Pipeyield keeps the file and the review for 24 hours, or 7 days if they ask for the review by email, and then their email address is kept with it for those 7 days.
