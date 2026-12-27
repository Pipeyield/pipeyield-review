# Changelog

Notable changes.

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
