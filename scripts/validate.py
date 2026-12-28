#!/usr/bin/env python3
"""Repository checks: skills, guides, tests, links, manifests, install commands, wording.

    python scripts/validate.py
"""
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AREAS = ("google-ads", "seo", "geo")
LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
SECTIONS = ("Inputs", "Steps", "Rules", "Output", "Worked example", "Sources")

JSON_FILES = (
    ".claude-plugin/marketplace.json", "server.json", "plugin/.claude-plugin/plugin.json", "plugin/.mcp.json",
)
REQUIRED_FILES = JSON_FILES + (
    "README.md", "AGENTS.md", "INSTALL_FOR_AGENTS.md", "LICENSE", "CONTRIBUTING.md",
    "SECURITY.md", "CHANGELOG.md", "docs/safety.md", "icon.png",
    ".github/workflows/pr-check.yml", "llms-install.md",
)

# A tool is listed only after a recorded real run of the skills in it. To add one,
# add its "###" block to README.md and its lines here and in INSTALL_FOR_AGENTS.md.
# Every install line anywhere must be one of these, character for character.
INSTALL_COMMANDS = (
    "/plugin marketplace add Pipeyield/pipeyield-review",
    "/plugin install pipeyield@pipeyield",
    "git clone https://github.com/Pipeyield/pipeyield-review",
    "mkdir -p ~/.claude/skills",
    "cp -r pipeyield-review/skills/google-ads-audit ~/.claude/skills/",
    "mkdir -p ~/.claude/skills",
    "cp -r pipeyield-review/skills/* ~/.claude/skills/",
)
COMMAND_START = re.compile(
    r"^\s*(/plugin |claude plugin |codex (plugin|mcp) |gemini (extensions|skills|mcp) |git clone |npx skills |cp -r |mkdir -p )"
)

# Values that must not change by accident. frozen.json can't guard them: its hashes are
# made anew for every plugin version, also when one of these is wrong.
CONNECTOR = "https://app.pipeyield.com/mcp"
REGISTRY_NAME = "com.pipeyield/search-term-review"
PLUGIN_NAME = "pipeyield"

# Only these two docs may say "free trial": they explain the plugin's trial and plans.
FREE_TRIAL_DOCS = {"docs/safety.md", "docs/plugin.md"}

# Words that must not appear in public text.
BANNED = {
    "price or plan wording": r"\$\s?\d+\s?(/|per )\s?(mo|month|year)|free trial|\bupgrade (to|your plan)\b|\bsubscribe\b|credit card|\bpricing page\b",
    "sign-up wording": r"\bsign[- ]?up\b|\bcreate (a|your) (free )?account\b",
    "endorsement claim": r"officially supported|anthropic[- ]verified|google[- ]certified|\bverified by (anthropic|google|openai)\b|\bpartner of (google|anthropic)\b",
    "rival name": r"notfair|adspirer|nowork",
    "file-handling wording": r"\bcsv\b|\bxlsx\b|\bupload|\bexport (a|the|your) (file|report)|\bexport file|\bdownload (a|the|your) (file|report)",
    # Not /guides/ or /review-like names: the lookahead lets /guides/... pass and still blocks /guide, /guide/x, /review, /review/sample.
    "old product link": r"pipeyield\.com/(review|guide)(?![a-z-])",
    # The Google Ads API has one scope, read and change.
    "read-only wording": r"\bread[- ]only\b",
}


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def rel(path):
    return path.relative_to(ROOT).as_posix()


def frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not match:
        return None
    fields = {}
    for line in match.group(1).split("\n"):
        key, sep, value = line.partition(":")
        if not sep or not re.match(r"^[A-Za-z_-]+$", key):
            return None
        fields[key] = value.strip()
    return fields


def check_skills(errors):
    skills = sorted(p.name for p in (ROOT / "skills").iterdir() if p.is_dir())
    guides_used = set()
    for name in skills:
        path = ROOT / "skills" / name / "SKILL.md"
        if not path.is_file():
            errors.append(f"skills/{name}: no SKILL.md")
            continue
        text = read(path)
        fields = frontmatter(text)
        if fields is None:
            errors.append(f"{rel(path)}: frontmatter missing or not simple key: value lines")
            continue
        if set(fields) != {"name", "description"}:
            errors.append(f"{rel(path)}: frontmatter must be exactly name and description")
        if fields.get("name") != name:
            errors.append(f"{rel(path)}: name differs from folder")
        if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name) or len(name) > 64:
            errors.append(f"{rel(path)}: bad skill name")
        if re.search(r"claude|anthropic", name):
            errors.append(f"{rel(path)}: reserved word in name")
        description = fields.get("description", "")
        if not 60 <= len(description) <= 1024:
            errors.append(f"{rel(path)}: description length {len(description)} (60 to 1024)")
        if "Use when" not in description:
            errors.append(f"{rel(path)}: description needs a 'Use when' clause")
        if re.search(r"[<>]", description) or description[:1] in "\"'" or ": " in description:
            errors.append(f"{rel(path)}: description has < >, a leading quote or ': ' (breaks YAML)")
        source = re.search(r"<!-- source: (\S+) -->", text)
        if not source:
            errors.append(f"{rel(path)}: not synced (run scripts/sync.py)")
        else:
            guides_used.add(source.group(1))
    return skills, guides_used


def check_guides(errors, guides_used):
    guides = sorted(p for area in AREAS for p in (ROOT / area).glob("*/WORKFLOW.md"))
    for guide in guides:
        text = read(guide)
        if rel(guide) not in guides_used:
            errors.append(f"{rel(guide)}: no skill points to this guide")
        headings = re.findall(r"^## (.+?)\s*$", text, re.M)
        for section in SECTIONS:
            if not any(h.lower().startswith(section.lower()) for h in headings):
                errors.append(f"{rel(guide)}: missing section '{section}'")
        sources = text.split("## Sources", 1)[-1]
        if "https://" not in sources:
            errors.append(f"{rel(guide)}: Sources has no https link")
        tests = guide.parent / "TESTS.md"
        if not tests.is_file():
            errors.append(f"{rel(guide.parent)}: no TESTS.md")
            continue
        blocks = re.split(r"^## Test \d+", read(tests), flags=re.M)[1:]
        if len(blocks) < 3:
            errors.append(f"{rel(tests)}: {len(blocks)} tests, need at least 3")
        for number, block in enumerate(blocks, 1):
            if "**Prompt:**" not in block or "**Expected:**" not in block:
                errors.append(f"{rel(tests)}: test {number} needs **Prompt:** and **Expected:**")
    return guides


def check_links(errors):
    for path in ROOT.rglob("*.md"):
        text = re.sub(r"```.*?```", "", read(path), flags=re.S)
        text = re.sub(r"`[^`\n]*`", "", text)
        for link in LINK.findall(text):
            if re.match(r"^[a-z]+:", link) or link.startswith("#"):
                if link.startswith("http:"):
                    errors.append(f"{rel(path)}: insecure link {link}")
                continue
            target = (path.parent / link.split("#", 1)[0]).resolve()
            if not target.exists():
                errors.append(f"{rel(path)}: broken link {link}")
            elif "skills" == path.relative_to(ROOT).parts[0]:
                skill_dir = ROOT / "skills" / path.relative_to(ROOT).parts[1]
                if skill_dir.resolve() not in target.parents:
                    errors.append(f"{rel(path)}: link leaves the skill folder: {link}")


def check_manifests(errors, skills):
    """The published plugin and its marketplace stay byte-identical to the public commit; no new root manifest."""
    frozen = json.loads(read(ROOT / "scripts" / "frozen.json"))
    for name, digest in frozen["sha256"].items():
        path = ROOT / name
        if not path.is_file():
            errors.append(f"{name}: missing (frozen at {frozen['base']})")
        elif hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest() != digest:
            errors.append(f"{name}: differs from {frozen['base']} (frozen)")
    for path in sorted((ROOT / "plugin").rglob("*")):
        if path.is_file() and rel(path) not in frozen["sha256"]:
            errors.append(f"{rel(path)}: not in scripts/frozen.json, so a change would go unnoticed")
    for name in ("plugin", ".claude-plugin/plugin.json", ".mcp.json", ".agents", ".codex-plugin",
                 ".cursor-plugin", "plugin.json", "gemini-extension.json", "mcp.json"):
        if (ROOT / name).exists() and name != "plugin" and name != ".claude-plugin/plugin.json" or name == ".claude-plugin/plugin.json" and (ROOT / name).exists():
            errors.append(f"{name}: a new root manifest is not allowed (install would get a second copy)")
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    if [entry.get("source") for entry in market["plugins"]] != ["./plugin"] or "renames" in market:
        errors.append(".claude-plugin/marketplace.json: must list only ./plugin and no renames")
    try:
        version = json.loads(read(ROOT / "plugin" / ".claude-plugin" / "plugin.json")).get("version")
    except (OSError, ValueError) as error:
        errors.append(f"plugin/.claude-plugin/plugin.json: {error}")
        return None
    if f"## [{version}]" not in read(ROOT / "CHANGELOG.md"):
        errors.append(f"CHANGELOG.md: no entry for {version}")
    return version


def check_fixed_values(errors):
    """Connector address, registry name, registry description and plugin name."""
    server = json.loads(read(ROOT / "server.json"))
    connector = json.loads(read(ROOT / "plugin" / ".mcp.json"))
    plugin = json.loads(read(ROOT / "plugin" / ".claude-plugin" / "plugin.json"))
    market = json.loads(read(ROOT / ".claude-plugin" / "marketplace.json"))
    addresses = {
        "plugin/.mcp.json": [s.get("url") for s in connector.get("mcpServers", {}).values()],
        "server.json": [r.get("url") for r in server.get("remotes", [])],
    }
    for where, urls in addresses.items():
        if urls != [CONNECTOR]:
            errors.append(f"{where}: connector address {urls}, must be only {CONNECTOR}")
    if server.get("name") != REGISTRY_NAME:
        errors.append(f"server.json: registry name {server.get('name')}, must stay {REGISTRY_NAME}")
    length = len(server.get("description", ""))
    if not 1 <= length <= 100:
        errors.append(f"server.json: description has {length} characters (1 to 100)")
    if plugin.get("name") != PLUGIN_NAME:
        errors.append(f"plugin/.claude-plugin/plugin.json: name {plugin.get('name')}, must stay {PLUGIN_NAME}")
    names = [entry.get("name") for entry in market.get("plugins", [])]
    if names != [PLUGIN_NAME]:
        errors.append(f".claude-plugin/marketplace.json: plugin names {names}, must be only {PLUGIN_NAME}")


def check_install_commands(errors):
    seen = set()
    for path in ROOT.rglob("*.md"):
        if path.name in ("CHANGELOG.md", "TESTS.md") or path.is_relative_to(ROOT / "plugin"):
            continue
        for block in re.findall(r"^```[^\n]*\n(.*?)^```", read(path), flags=re.M | re.S):
            for line in block.split("\n"):
                if COMMAND_START.match(line):
                    if line.strip() not in INSTALL_COMMANDS:
                        errors.append(f"{rel(path)}: install command differs: {line.strip()}")
                    elif path.name == "README.md" and path.parent == ROOT:
                        seen.add(line.strip())
    for command in INSTALL_COMMANDS:
        if command not in seen:
            errors.append(f"README.md: missing install command: {command}")


def check_coverage(errors, skills):
    readme = read(ROOT / "README.md")
    router = read(ROOT / "AGENTS.md")
    for name in skills:
        if f"(skills/{name}/SKILL.md)" not in readme:
            errors.append(f"README.md: skill not listed: {name}")
        if f"`{name}`" not in router:
            errors.append(f"AGENTS.md: skill not routed: {name}")
    for name in re.findall(r"^\|[^|]*\| `([a-z0-9-]+)` \|\s*$", router, re.M):
        if name not in skills:
            errors.append(f"AGENTS.md: routes to a missing skill: {name}")


def check_wording(errors):
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in (".md", ".json", ".yml") or path.is_relative_to(ROOT / "plugin"):
            continue
        text = read(path)
        if path.name == "CHANGELOG.md":
            # Only the newest entry; older entries are history.
            text = text.split("\n## [", 2)
            text = "\n## [".join(text[:2])
        for label, pattern in BANNED.items():
            if label == "price or plan wording" and path.relative_to(ROOT).as_posix() in FREE_TRIAL_DOCS:
                # These two docs describe the plugin's free trial. Their text is passed and true.
                pattern = pattern.replace("|free trial|", "|")
            match = re.search(pattern, text, re.I)
            if match:
                errors.append(f"{rel(path)}: {label}: '{match.group(0)}'")
        for bad in ("—", "\r"):
            if bad == "—" and bad in text:
                errors.append(f"{rel(path)}: long dash found; use plain punctuation")


def check_generated(errors):
    """Every generated skill file must match what scripts/sync.py writes now (shared copies included)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import sync

    files, _stale, _errors = sync.planned()
    for path, text in sorted(files.items()):
        if path.is_file() and read(path) != text:
            errors.append(f"{rel(path)}: out of date with its source (run scripts/sync.py)")


def main():
    errors = []
    for name in REQUIRED_FILES:
        if not (ROOT / name).is_file():
            errors.append(f"missing file: {name}")
    skills, guides_used = check_skills(errors)
    guides = check_guides(errors, guides_used)
    check_links(errors)
    version = check_manifests(errors, skills)
    check_fixed_values(errors)
    check_install_commands(errors)
    check_coverage(errors, skills)
    check_generated(errors)
    check_wording(errors)
    for error in errors:
        print("ERROR", error)
    print(f"validate: {len(skills)} skills, {len(guides)} guides, version {version}, {len(errors)} errors")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
