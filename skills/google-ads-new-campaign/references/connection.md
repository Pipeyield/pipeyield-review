# When the connector isn't there, or isn't connected

Some jobs in this pack work on a live Google Ads account through the Pipeyield connector. Use this file whenever one of those jobs starts.

## 1. Is the connector installed in this session?
Look for the connector's tools (for example `list_accounts`). If none are listed:
- Say in one line that this job reads the live account through the Pipeyield connector, which isn't installed in this AI tool yet, and that the pack's README has the install steps for each tool.
- Offer the job's no-account version when there is one (each workflow names it). Example: "If you paste your search terms into the chat, I can build the negative list from them now."
- Stop. Don't guess at the account.

## 2. Is a Google Ads account connected?
Call `get_started` if it's listed, else `list_accounts`. If the reply says the person needs to connect, or carries a setup or connect link:
- Pass that reply on as it came, link included, in one short message.
- Never write a link yourself, never shorten or rename it, and never describe pricing, plans or limits beyond what the reply says.
- Wait for the person to say they've connected, then call the same tool again.

## 3. More than one account
If more than one account is listed and the person hasn't named one, show the list (name and customer ID) and ask which. Never pick for them. Use the chosen account for every call in the job.

## 4. A tool says a limit was reached, or refuses
Show the reply exactly as it came, including any link, then stop the job. Don't retry, don't switch to another tool to get the same data, and don't summarise the limit in your own words.

## 5. The demo account
If replies say it's the demo account, say so at the top of every answer, so numbers are never mistaken for the person's own. When they want their own account, the connector names the step.
