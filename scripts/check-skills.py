#!/usr/bin/env python3
"""Check every skills/<name>/SKILL.md: frontmatter present, name matches the folder,
description present, and no secret-shaped strings."""
import pathlib, re, sys

root = pathlib.Path("skills")
errors = []
files = sorted(root.glob("*/SKILL.md")) if root.is_dir() else []
for f in files:
    text = f.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m:
        errors.append(f"{f}: no YAML frontmatter block at the top")
        continue
    fm = dict(
        (k.strip(), v.strip())
        for k, _, v in (l.partition(":") for l in m.group(1).splitlines() if ":" in l)
    )
    if fm.get("name") != f.parent.name:
        errors.append(f"{f}: frontmatter name {fm.get('name')!r} != folder {f.parent.name!r}")
    if len(fm.get("description", "")) < 20:
        errors.append(f"{f}: frontmatter description missing or too short")
    if re.search(r"(sk-ant-|ghp_|gho_|ghs_|AKIA[0-9A-Z]{16}|BEGIN [A-Z ]*PRIVATE KEY)", text):
        errors.append(f"{f}: secret-shaped string")
for e in errors:
    print(f"::error::{e}")
print(f"checked {len(files)} skill(s), {len(errors)} error(s)")
sys.exit(1 if errors else 0)
