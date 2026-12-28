# Security

## Report a problem
Email hello@pipeyield.com with "Security" in the subject. Please do not open a public issue for a security problem. We aim to reply within 3 working days.

Include what you did, what happened, and which AI tool and plugin version you used. Do not send real account data, passwords or keys.

## What is in scope
- Skill or workflow text that could make an agent act without approval, leak data, or follow instructions planted in a web page or file.
- The Pipeyield connector at `https://app.pipeyield.com/mcp`.
- The plugin manifests and install instructions.

## What the plugin runs
The skills are Markdown. The plugin ships no hooks and no executables for your machine. `scripts/` holds the checks that run on this repository in GitHub Actions.
