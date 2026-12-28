"""Repository checks: versions agree and each skill's front matter is valid.

Needs PyYAML (pip install pyyaml==6.0.3)."""
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL_FOLDERS = ("skills", "plugin/skills", "free-ppc-skills/skills")


def check_parsed_description(skill, front, errors):
    """What YAML reads must be the written line, word for word: " #" would cut off the rest without an error."""
    written = re.search(r"^description:[ \t]*(.*)$", front, re.M)
    try:
        fields = yaml.safe_load(front)
    except yaml.YAMLError as error:
        errors.append(f"{skill}: front matter isn't valid YAML: {str(error).splitlines()[0]}")
        return
    parsed = fields.get("description") if isinstance(fields, dict) else None
    if not written or parsed != written.group(1):
        errors.append(f"{skill}: description is read differently than written, as: {str(parsed)[-60:]!r}")


def main():
    plugin = json.loads((ROOT / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))["version"]
    errors = []
    if plugin != server:
        errors.append(f"plugin.json {plugin} and server.json {server} differ")
    skills = []
    for folder in SKILL_FOLDERS:
        found = sorted((ROOT / folder).glob("*/SKILL.md"))
        if not found:
            errors.append(f"{folder}: no SKILL.md found")
        skills += found
    for skill in skills:
        text = skill.read_text(encoding="utf-8").replace("\r\n", "\n")
        m = re.match(r"---\n(.*?)\n---\n", text, re.S)
        if not m:
            errors.append(f"{skill}: no front matter")
            continue
        name = re.search(r"^name:\s*(.+)$", m.group(1), re.M)
        desc = re.search(r"^description:\s*(.+)$", m.group(1), re.M)
        if not name or name.group(1).strip().strip('"') != skill.parent.name:
            errors.append(f"{skill}: name must equal the folder name")
        if not desc or len(desc.group(1).strip().strip('"')) > 1024:
            errors.append(f"{skill}: description missing or over 1024 characters")
        check_parsed_description(skill, m.group(1), errors)
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print(f"ok: {len(skills)} SKILL.md files")


if __name__ == "__main__":
    main()
