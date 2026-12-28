#!/usr/bin/env python3
"""Copy each guide into its skill folder so every skill is self-contained.

Source of truth: <area>/<job>/WORKFLOW.md plus the local .md files it links to.
Generated:       skills/<name>/references/*, the body of skills/<name>/SKILL.md


    python scripts/sync.py           write the generated files
    python scripts/sync.py --check   fail if anything is out of date
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AREAS = ("google-ads", "seo", "geo")
LINK = re.compile(r"\[([^\]]*)\]\(([^)\s]+)\)")
MARKER = re.compile(r"<!--\s*source:\s*(\S+)\s*-->")


def read(path):
    return path.read_text(encoding="utf-8").replace("\r\n", "\n")


def local_target(link):
    """Return the path part of a relative .md link, or None for anything else."""
    if re.match(r"^[a-z]+:", link) or link.startswith("#"):
        return None
    path = link.split("#", 1)[0]
    return path if path.endswith(".md") else None


def split_frontmatter(text):
    match = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    if not match:
        raise ValueError("no frontmatter")
    return match.group(1), match.group(2)


def find_source(skill_md, body):
    marked = MARKER.search(body)
    if marked:
        return (ROOT / marked.group(1)).resolve()
    for _, link in LINK.findall(body):
        target = local_target(link)
        if target and target.endswith("WORKFLOW.md"):
            return (skill_md.parent / target).resolve()
    raise ValueError("no link to a WORKFLOW.md and no source marker")


def collect(workflow):
    """Map each file the guide needs to its name inside references/."""
    names = {workflow: "workflow.md"}
    queue = [workflow]
    while queue:
        current = queue.pop(0)
        for _, link in LINK.findall(read(current)):
            target = local_target(link)
            if not target:
                continue
            path = (current.parent / target).resolve()
            if path in names:
                continue
            if not path.is_file() or ROOT not in path.parents:
                raise ValueError(f"{current.relative_to(ROOT)}: broken or outside link {link}")
            name = "workflow.md" if path.name == "WORKFLOW.md" else path.name
            if path.name == "WORKFLOW.md":
                name = f"{path.parent.name}-workflow.md"
            if name in names.values():
                raise ValueError(f"two files named {name} needed by {workflow.relative_to(ROOT)}")
            names[path] = name
            queue.append(path)
    return names


def rewrite(path, names):
    def swap(match):
        text, link = match.group(1), match.group(2)
        target = local_target(link)
        if not target:
            return match.group(0)
        anchor = "#" + link.split("#", 1)[1] if "#" in link else ""
        return f"[{text}]({names[(path.parent / target).resolve()]}{anchor})"

    return LINK.sub(swap, read(path))


def skill_body(workflow, names):
    others = [n for n in names.values() if n != "workflow.md"]
    lines = [
        "",
        f"<!-- source: {workflow.relative_to(ROOT).as_posix()} -->",
        "Read [the full workflow](references/workflow.md) completely, then follow it.",
    ]
    if others:
        links = ", ".join(f"[{n}](references/{n})" for n in sorted(others))
        lines.append(f"It relies on these files; read each one when the workflow points to it: {links}.")
    lines.append(
        "If a file cannot be read, stop and say so: the skill is not complete without it. "
        "Do not do the job from memory."
    )
    return "\n".join(lines) + "\n"


def planned():
    """Return ({path: content}, [stale files], [errors])."""
    files, stale, errors, skills = {}, [], [], []
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        name = skill_md.parent.name
        skills.append(f"./skills/{name}")
        try:
            front, body = split_frontmatter(read(skill_md))
            workflow = find_source(skill_md, body)
            if not workflow.is_file() or workflow.relative_to(ROOT).parts[0] not in AREAS:
                raise ValueError(f"guide not found: {workflow}")
            names = collect(workflow)
        except ValueError as error:
            errors.append(f"skills/{name}/SKILL.md: {error}")
            continue
        refs = skill_md.parent / "references"
        for source, ref_name in names.items():
            files[refs / ref_name] = rewrite(source, names)
        files[skill_md] = f"---\n{front}\n---\n{skill_body(workflow, names)}"
        if refs.is_dir():
            stale += [p for p in refs.iterdir() if p.name not in names.values()]

    return files, stale, errors


def main():
    check = "--check" in sys.argv[1:]
    files, stale, errors = planned()
    outdated = [p for p, content in files.items() if not p.is_file() or read(p) != content]
    if check:
        errors += [f"out of date: {p.relative_to(ROOT).as_posix()}" for p in outdated]
        errors += [f"stale file: {p.relative_to(ROOT).as_posix()}" for p in stale]
    else:
        for path in outdated:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(files[path], encoding="utf-8", newline="\n")
        for path in stale:
            path.unlink()
        print(f"sync: {len(outdated)} written, {len(stale)} removed")
    for error in errors:
        print("ERROR", error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
