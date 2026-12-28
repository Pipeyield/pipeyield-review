# Install instructions for AI agents

You are installing the Pipeyield skills for your user. Follow these steps in order. Ask before running any command, and show the command first.

## 1. Find out which tool you are
Claude Code. Codex is not tested yet. If you can't tell, ask the user.

## 2. Install

Claude Code (the user types these in the chat box; you cannot run slash commands for them):
```
/plugin marketplace add Pipeyield/pipeyield-review
/plugin install pipeyield@pipeyield
```

Any agent that reads `SKILL.md` folders: clone the repository and copy only the skill folders the user needs into the agent's skills folder. For Claude Code that is `~/.claude/skills/`:
```
git clone https://github.com/Pipeyield/pipeyield-review
mkdir -p ~/.claude/skills
cp -r pipeyield-review/skills/google-ads-audit ~/.claude/skills/
```

The whole pack at once (36 folders):
```
mkdir -p ~/.claude/skills
cp -r pipeyield-review/skills/* ~/.claude/skills/
```

Any other tool: it has not been tested with this pack yet. Say so, then read `AGENTS.md` to pick skills by hand.

## 3. Connect Google Ads (Claude and Claude Code only, and only if the user wants account skills)

- Claude Code: the user runs `/mcp`, picks `pipeyield` and signs in themselves in their browser. Never ask them for a password or a code.
- Any other tool: say that the account skills need Claude or Claude Code. Don't try to add the connector.

## 4. Check and hand back
Confirm the skills are listed. Then say:

"Pipeyield skills are installed. Try: 'Audit this page for SEO' with a page address, or paste your search terms into the chat and ask for a negative keyword list."
