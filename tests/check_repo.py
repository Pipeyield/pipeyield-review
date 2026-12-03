"""Repository checks: versions agree and each skill's front matter is valid."""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent


def main():
    plugin = json.loads((ROOT / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))["version"]
    server = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))["version"]
    errors = []
    if plugin != server:
        errors.append(f"plugin.json {plugin} and server.json {server} differ")
    for skill in sorted([*(ROOT / "skills").glob("*/SKILL.md"), *(ROOT / "plugin" / "skills").glob("*/SKILL.md")]):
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
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("ok")


if __name__ == "__main__":
    main()
