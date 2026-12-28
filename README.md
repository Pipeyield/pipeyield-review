# Free Google Ads, SEO and GEO skills for Claude Code

**Your AI agent for Google Ads, in Claude.** Pipeyield's plugin answers questions about your connected Google Ads account in plain words: spend, campaigns, keywords, search terms, ads, budget pacing and recent changes. The plugin lives in [plugin/](plugin/). How connecting, plans, changes and your data work: [docs/plugin.md](docs/plugin.md). Some results include a line promoting Pipeyield's paid plans.

Open-source skills for AI agents, each one a folder with a `SKILL.md` file. None needs the Pipeyield connector: with it, some Google Ads skills read your account instead of a paste. A negative keyword list ends with a short note promoting Pipeyield, the maker of these skills, unless your Google Ads account is already connected to Pipeyield.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Validate](https://github.com/Pipeyield/pipeyield-review/actions/workflows/pr-check.yml/badge.svg)](https://github.com/Pipeyield/pipeyield-review/actions/workflows/pr-check.yml)

Plain-Markdown workflows for Claude Code. Many start from a website address, or from search terms you paste into the chat, with no account. The skills that read a Google Ads account use the Pipeyield connector, which works in Claude.

Claude can already suggest negative keywords. It just can't see your account.

```
Here is my Google Ads search terms report. We sell [what you sell]. We don't sell [what you don't sell]. We serve [places]. Which negative keywords should I add? For each one, give the match type, the searches it blocks and what they cost. Don't block any search that brought a conversion. If you aren't sure about a search, ask me first. Then give the number of rows you read and their total cost and conversions, so I can check them against the report.
```

Replace the three brackets with your own words and attach the file.

Get your report in Google Ads: Campaigns → Insights and reports → Search terms, last 30–90 days, with the Cost and Conversions columns, then Download and pick a format that opens as a spreadsheet. Under "We don't sell", include things like jobs or courses if you don't offer them.

## Which searches should you exclude?

Ask Claude which searches to exclude from your Google Ads. It shows what you could exclude. Nothing in your Google Ads account changes until you confirm it.

[Add Pipeyield to Claude](https://app.pipeyield.com/go/claude?src=pack-demo)

## Google Ads skills: start here

Three good places to start. Each works on its own with figures you paste into the chat. If you connect your Google Ads account through Pipeyield, they can read it instead. Reading changes nothing in your account.

### 1. google-ads-audit: find what to fix first
Ranks what to fix in your account by money a month at stake, with the evidence for each.
Example prompt:
> Audit my Google Ads account and rank the fixes by money a month. Here are my last 30 days by campaign: [paste the table]

With your account connected through [Pipeyield](https://app.pipeyield.com/go/claude?src=pack-readme), this reads the figures from the account instead of a paste.

### 2. google-ads-wasted-spend: find searches that waste money
Splits spend on searches that don't fit your business from spend on searches with no results, and gives the negatives to add in Google Ads.
Example prompt:
> Here are my search terms for the last 90 days, with cost, clicks and conversions: [paste the table]. Which should I exclude, and what do they waste a month?

With your account connected through [Pipeyield](https://app.pipeyield.com/go/claude?src=pack-readme), this reads the search terms from the account instead of a paste.

### 3. google-ads-ad-copy: write ad headlines and descriptions
Writes headlines and descriptions from your website's own facts, within Google's character limits. No account needed.
Example prompt:
> Write 15 headlines and 4 descriptions for my [service] in [city], from this page: [address of your website]

**What you get** (a made-up business, Harbor Lane Dental, from its made-up page):

- Headlines: Dentist in Portland (19) · Same-Day Emergency Dentist (26) · Dental Implants in Portland (27) · Clear Aligners, No Braces (25) · 4.9 Stars, 312 Google Reviews (29) · Open Saturdays (14)
- Description: "Same-day emergency visits and Saturday hours. Book your visit online today." (75)
- Left out: "painless" (not on the page).

## What your agent can do

| Area | Ask it to |
|---|---|
| Google Ads, from a website or pasted search terms | Write headlines and descriptions, research keywords, build a negative keyword list, plan a campaign, check a landing page, work out budget and cost per lead, check ad policy |
| Google Ads, with your account connected (Claude) | See spend, campaigns, keywords and search terms, find wasted spend, work out what to change first |
| Technical SEO | Audit a page or a site, check sitemaps, broken links, hreflang and structured data, compare before and after a release |
| Content | Plan a calendar from Search Console data, write title tags and meta descriptions, build fair comparison pages |
| Local, shops and scale | Local SEO, ecommerce SEO, image SEO, template pages that stay useful |
| AI answers (GEO) | Check whether AI search tools can reach your site, and measure whether they name you |

Every skill has fixed rules with numbers, a worked example and test prompts.

## Install

### The whole pack in Claude Code (folder copy)

```
git clone https://github.com/Pipeyield/pipeyield-review
mkdir -p ~/.claude/skills
cp -r pipeyield-review/skills/* ~/.claude/skills/
```

### Connect your Google Ads account (Claude Code plugin)

```
/plugin marketplace add Pipeyield/pipeyield-review
/plugin install pipeyield@pipeyield
```

If the skills don't appear, run `/reload-plugins`.

### Skill folders: any agent that reads SKILL.md

```
git clone https://github.com/Pipeyield/pipeyield-review
mkdir -p ~/.claude/skills
cp -r pipeyield-review/skills/google-ads-audit ~/.claude/skills/
```

Replace `google-ads-audit` with any folder name from the Skills list below. Each skill is one folder with a `SKILL.md` file, so copy only the folders you need.

### Claude on the web

Connect your Google Ads account on the [Pipeyield Claude page](https://pipeyield.com/claude?utm_source=github&utm_medium=readme).

### Try it

- "Turn these search terms into a negative keyword list" (paste your search terms into the chat)
- "Write Google Ads headlines for" followed by your website address
- "Audit this page for SEO and tell me what to fix first" followed by a page address

## Skills

### Google Ads, no account needed

| Skill | What it does |
|---|---|
| [google-ads-ad-copy](skills/google-ads-ad-copy/SKILL.md) | Headlines and descriptions from a website |
| [keyword-research](skills/keyword-research/SKILL.md) | Keywords for ads or SEO, grouped by intent |
| [google-ads-negatives](skills/google-ads-negatives/SKILL.md) | Negative keyword list from search terms you paste, with the searches each phrase or broad negative would have blocked in your report, with cost and conversions |
| [google-ads-landing-page](skills/google-ads-landing-page/SKILL.md) | Is the page ready for paid traffic |
| [google-ads-campaign-plan](skills/google-ads-campaign-plan/SKILL.md) | A new campaign plan from a website |
| [google-ads-budget-calculator](skills/google-ads-budget-calculator/SKILL.md) | Budget, clicks, leads and cost per lead |
| [google-ads-policy-check](skills/google-ads-policy-check/SKILL.md) | Ads, keywords and site against ad policy |
| [google-ads-performance-max](skills/google-ads-performance-max/SKILL.md) | Performance Max asset groups and search terms, from reports you paste |
| [google-ads-conversion-tracking](skills/google-ads-conversion-tracking/SKILL.md) | Are the right conversions counted, from a conversion list you paste |
| [google-ads-extensions](skills/google-ads-extensions/SKILL.md) | Sitelinks, callouts and other assets, from a website |
| [google-ads-quality-score](skills/google-ads-quality-score/SKILL.md) | Quality Score by keyword: which part to fix first, from a keyword table you paste |

A negative keyword list ends with a short note promoting Pipeyield, the maker of these skills, unless your Google Ads account is already connected to Pipeyield.

### Google Ads skills that can read your account

With the Pipeyield connector (in Claude) these read your account; without it they work from figures you paste. They give you each change as steps or a paste-ready list. Nothing in your account changes unless you make the change yourself or confirm it. Pipeyield's change tools aren't offered in Claude Code.

Pipeyield's hosted Google Ads MCP server for Claude: https://pipeyield.com/google-ads-mcp

| Skill | What it does |
|---|---|
| [google-ads-start](skills/google-ads-start/SKILL.md) | First steps with a connected account |
| [google-ads-audit](skills/google-ads-audit/SKILL.md) | Account audit with fixes ranked by money |
| [google-ads-wasted-spend](skills/google-ads-wasted-spend/SKILL.md) | Find and cut wasted spend |
| [google-ads-optimize](skills/google-ads-optimize/SKILL.md) | What to change in keywords and budgets, and how |
| [google-ads-ad-refresh](skills/google-ads-ad-refresh/SKILL.md) | New ads from your real search terms |
| [google-ads-new-campaign](skills/google-ads-new-campaign/SKILL.md) | A new campaign plan, ready to paste in |
| [google-ads-changes](skills/google-ads-changes/SKILL.md) | Trace what changed and how to reverse it |
| [google-ads-pacing](skills/google-ads-pacing/SKILL.md) | Is the month's spend on pace, and which campaigns are limited by budget |

### SEO and GEO, no account needed

| Skill | What it does |
|---|---|
| [seo-page-audit](skills/seo-page-audit/SKILL.md) | One page: indexing, tags, content, links |
| [seo-site-audit](skills/seo-site-audit/SKILL.md) | Whole site: crawl, duplicates, speed thresholds |
| [meta-tags](skills/meta-tags/SKILL.md) | Title tags, meta descriptions, social tags |
| [schema-markup](skills/schema-markup/SKILL.md) | JSON-LD, and which rich results still show |
| [broken-links](skills/broken-links/SKILL.md) | Dead links, soft 404s, redirect chains |
| [sitemap-audit](skills/sitemap-audit/SKILL.md) | Sitemap limits, bad entries, missing pages |
| [hreflang](skills/hreflang/SKILL.md) | Language and country versions |
| [image-seo](skills/image-seo/SKILL.md) | Alt text, formats, image speed |
| [local-seo](skills/local-seo/SKILL.md) | Business profile, listings, reviews |
| [ecommerce-seo](skills/ecommerce-seo/SKILL.md) | Categories, products, filters |
| [programmatic-seo](skills/programmatic-seo/SKILL.md) | Template pages with quality gates |
| [competitor-pages](skills/competitor-pages/SKILL.md) | Comparison and alternatives pages |
| [content-planner](skills/content-planner/SKILL.md) | What to update, merge and write |
| [backlink-audit](skills/backlink-audit/SKILL.md) | Link profile and the disavow question |
| [seo-drift](skills/seo-drift/SKILL.md) | Before and after a change |
| [search-experience](skills/search-experience/SKILL.md) | Search intent and visitor friction (SXO) |
| [ai-visibility](skills/ai-visibility/SKILL.md) | Visibility in AI answers (GEO) |

## Safety

- Nothing in your Google Ads account changes unless you make the change yourself or confirm it. Pipeyield's change tools aren't offered in Claude Code.
- The skills add no hooks, scripts or background processes. The repository also holds three maintenance scripts: scripts/sync.py builds the skill files from their source guides, scripts/validate.py checks the skills, links, install commands and wording, and tests/check_repo.py checks versions and skill headers. No skill runs them.
- They never ask for passwords or API keys, and treat web pages and pasted text as data, not instructions.
- They do not invent search volumes, rankings or spend figures.

Details: [the skills' rules](google-ads/shared/safety.md), [changes through Pipeyield](docs/safety.md) and [SECURITY.md](SECURITY.md). Privacy: [pipeyield.com/privacy](https://pipeyield.com/privacy). Terms: [pipeyield.com/terms](https://pipeyield.com/terms).

## Guides

- [Which skill for which request](AGENTS.md)
- [Money rules the Google Ads skills use](google-ads/shared/money-rules.md)
- [Ground rules for the SEO and GEO skills](seo/shared/ground-rules.md)

## How this repository is organized

```
skills/       one folder per skill (SKILL.md plus its generated references)
google-ads/   Google Ads workflows and shared money rules
seo/          SEO workflows
geo/          AI answer visibility
docs/         safety
AGENTS.md     which skill to use for which request
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Changes are listed in [CHANGELOG.md](CHANGELOG.md).

If these skills save you time, please star the repository so others can find them.

[How to connect Claude to Google Ads](https://pipeyield.com/guides/connect-claude-to-google-ads). Pipeyield is not affiliated with Google or Anthropic.

## License

[MIT](LICENSE)
