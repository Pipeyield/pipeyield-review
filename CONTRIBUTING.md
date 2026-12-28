# Contributing

Fixes and new skills are welcome. One skill, or one clear improvement, per pull request.

## Layout
- `<area>/<job>/WORKFLOW.md`: the guide. Edit this.
- `<area>/<job>/TESTS.md`: at least 3 test prompts with expected results.
- `skills/<name>/SKILL.md`: the short entry file. Its `references/` folder is generated; do not edit it.

## A workflow needs
- The sections `Inputs`, `Steps`, `Rules`, `Output`, `Worked example`, `Sources`.
- Rules with numbers where a number is possible, and a note when a number is our own rule of thumb rather than a platform's limit.
- Sources from the platform's own documentation where one exists.
- Your own words. Do not paste text from other projects or sites.
- No prices, account-creation prompts or claims of endorsement.

## Before you open a pull request
```
python scripts/sync.py
```
```
python scripts/validate.py
```

`sync.py` copies each guide into its skill folder. `validate.py` must report no errors. Add a line to `CHANGELOG.md`, and a row to `AGENTS.md` and `README.md` for a new skill.

Then run at least one prompt from `TESTS.md` in your agent and say in the pull request what happened.
