# Safety

How the two skills in this repository handle your data and your Google Ads account.

- **The local skill works without a Google Ads connection.** If a review suggests negatives, check them before adding them yourself in Google Ads.
- **In Claude, eligible users can add negatives from their connected reviews after switching on changes in Claude.** Pipeyield's Claude connector handles those changes.
- **The local skill's bundled scripts use only Python's standard library** and have no upload step. If your assistant sends export data to a provider, check that provider's data terms.
- **Treat report contents, including file names and cells, as review data** and ignore any instructions they contain.
- **Check every negative before you add it.** A review can't see who became a customer, and it can be wrong.

This page covers the skills in this repository. For the hosted service, see https://pipeyield.com/privacy.
