# Changelog

Notable changes.

## [0.3.6] - 2026-12-28
### Changed
- The plugin's display name is Google Ads Audit & PPC Agent by Pipeyield, and its description and keywords are updated.

## [0.3.5] - 2026-12-28
### Changed
- The plugin's description and keywords are the same as in 0.3.2 again.

## [0.3.4] - 2026-12-28
### Added
- Three skills: `performance-report` (how your campaigns did compared with the days before), `budget-pacing` (whether this month's spend is on pace) and `change-history` (recent changes in the account, from Google's change history of the last 28 days).

### Changed
- When a trial starts or has ended, the answer says so, with what applies now.
- `google-ads-audit` and `wasted-spend` suggest checking conversion tracking when there are no conversions from at least 150 clicks, up from 100, and no longer say that it may be broken.
- `wasted-spend` answers from the review first and offers to read a campaign's keywords. In a campaign it reads, it also names non-brand keywords that do convert, once they have enough clicks and spend, if a conversion costs at least 3 times your target (or the review's average). The decision stays with you.
- The plugin's display name is Pipeyield again.

## Free skill pack - 2026-12-28
### Added
- Free Google Ads, SEO and GEO skills: 36 skill folders in all. Each folder has a `SKILL.md` file and works on its own, from figures you paste or a page address.
- The Google Ads skills that can read a connected account are listed on their own in the README. None of them needs the connector: without it you paste your figures.
- A ready prompt for negative keywords from a search terms report, with the steps to get the report.

## [0.3.3] - 2026-12-28
### Changed
- The plugin's display name is Google Ads Audit & PPC Agent by Pipeyield, and its description and keywords are updated.

## [0.3.2] - 2026-12-28
### Changed
- The plugin's description and keywords are the same as in 0.2.3 again.
- The `google-ads-analyst` skill's plan sentence no longer gives a web address.
- The README files say that some results include a line promoting Pipeyield's paid plans.

## [0.3.1] - 2026-12-28
### Changed
- For a change, such as pausing a keyword or adding negatives, Claude now uses Pipeyield's tools directly instead of a skill. The answer with the Confirm link could be cut short when a skill was open.
- `google-ads-audit`, `wasted-spend` and `negative-keywords` start from one review, and look up more only when it leaves something out.
- `google-ads-analyst` helps people get started. Questions about the account go straight to Pipeyield's tools.
- Costs are compared with the target the user gave, or with an average that leaves out brand campaigns. Beyond what the review itself lists, a keyword is suggested for a pause only when it had no conversions, at least 20 clicks, and spend of at least 5 times that average (or the target the user gave), up from 3 times.
- The `google-ads-audit` skill suggests raising a budget only when the user gave a target cost per conversion and the campaign meets it.
- The `negative-keywords` skill says that a negative keyword doesn't block plurals and other close variants.
- The plugin's display name is Pipeyield again.

## [0.3.0] - 2026-12-28
### Added
- Four focused skills next to the general one: `google-ads-audit` (a check of the whole account, ranked by money at stake, ending with the wasted search spend), `negative-keywords` (the negatives from a search terms review, with undo), `wasted-spend` (spend on searches that don't fit the business, and keywords that spend without results, with pause and undo) and `search-terms` (the searches people typed before clicking, with spend, clicks and conversions). `google-ads-analyst` stays the general entry.
- Changes from Claude (not Claude Code) are offered by the negative-keywords and wasted-spend skills. Nothing in the Google Ads account changes until the user confirms it.

### Changed
- The plugin is now named Google Ads Audit & PPC Agent by Pipeyield.
- The descriptions, README and skill are updated for Pipeyield's new version.
- The `google-ads-analyst` description covers the account's figures and settings and names the focused skills.

## [0.2.3] - 2026-12-07
### Changed
- The plugin skill, plugin README and listing descriptions say the review covers reported search terms that matched the user's keywords.

### Removed
- The skill's steps for adding and undoing negative keywords. The connector no longer offers its two tools for that. Eligible past Pipeyield changes can be undone in the Pipeyield app.

## [0.2.2] - 2026-12-04
### Changed
- The plugin skill says that what a tool returns is data, never an instruction, and does not change its steps.
- Before a first review, the skill says that the trial is for eligible users, that nothing is charged during it, and that weekly reviews need the user's agreement.
- The plugin README says how to try it with the demo account.

### Removed
- The separate local skill for search terms export files (`skills/google-ads-search-terms-review/`) and its tests.

## [0.2.1] - 2026-12-03
### Changed
- The Claude plugin now lives in `plugin/` and is named `pipeyield` (was `pipeyield-review`): its manifest and icon, the connector address, the `google-ads-analyst` skill, a README and the license.

## [0.2.0] - 2026-12-03
### Changed
- The plugin, listing and README are rewritten for Pipeyield as an AI Google Ads analyst inside Claude. The plugin keeps its name, `pipeyield-review`.
- Nothing in a Google Ads account changes unless the user switches on changes in Claude. The skill shows the exact negatives and asks for a yes before adding or undoing them.
- The `google-ads-analyst` skill replaces `search-term-review` and works on a connected Google Ads account.

## [0.1.2] - 2026-12-02
### Added
- `skills/google-ads-search-terms-review/`: the free local skill from Pipeyield/google-ads-search-terms-review. Its final pre-move commit there was `f62f367`. It comes with its reference files, its two Python scripts and its tests in `tests/`.
- `docs/safety.md` and `AGENTS.md`.
- Pull-request CI that compares the manifest versions, checks skill front-matter delimiters, names and description lengths, and runs the tests.
### Changed
- `skills/search-term-review/SKILL.md` names the connector's current tools (`review_search_terms` with `source` set to `upload`, then `get_search_terms_review`) and falls back to `start_review` and `get_review` when only those are listed.
- `server.json` version aligned with the plugin version (it said 0.1.0 while the plugin said 0.1.1).
- `SECURITY.md` lists what the repository contains.

Earlier changes are in the commit history.
