# Security

To report a security problem in this plugin, or in Pipeyield's website or review service, email **hello@pipeyield.com**.

Please include what you found and the steps to reproduce it. Please don't open a public issue for a security problem.

We read every report and reply by email.

## What this repository holds

The repository contains the Claude plugin in `plugin/` (one skill and the remote connector configuration), a separate local skill, tests, CI and documentation. The hosted review runs on Pipeyield's server. The plugin uses Pipeyield's connector for connected Google Ads reviews. The local skill, `google-ads-search-terms-review`, has two Python scripts that use only Python's standard library.
