#!/usr/bin/env python3
"""Copy the shared references/ and scripts/ files into each skill folder.

Skill installers (npx skills, Codex, Cursor) copy one skill folder at a time, so a
skill must carry the files it links to. The sources live in references/ and
scripts/ at the repository root; skills/<name>/references and skills/<name>/scripts
are generated. Edit the sources, then run:

  python3 scripts/sync.py          # write the copies
  python3 scripts/sync.py --check  # exit 1 if a copy is missing or stale (CI)
"""
import pathlib
import re
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALWAYS = ["references/apppage-mcp.md", "references/output-contract.md", "references/apppage-web-tools.md"]
SCRIPT_FILES = {"check_metadata.py"}
LINK = re.compile(r"(references/[a-z0-9-]+\.md|scripts/[a-z0-9_]+\.py)")


def needed(skill_md):
    todo = list(ALWAYS) + LINK.findall(skill_md.read_text(encoding="utf-8"))
    seen = set()
    while todo:
        rel = todo.pop()
        if rel in seen:
            continue
        if rel.startswith("scripts/") and pathlib.Path(rel).name not in SCRIPT_FILES:
            continue
        seen.add(rel)
        src = ROOT / rel
        if not src.exists():
            raise SystemExit(f"{skill_md}: links to missing {rel}")
        if src.suffix == ".md":
            for link in re.findall(r"\(([a-z0-9-]+\.md)\)", src.read_text(encoding="utf-8")):
                todo.append("references/" + link)
            todo += LINK.findall(src.read_text(encoding="utf-8"))
    return sorted(seen)


def main():
    check = "--check" in sys.argv
    problems = 0
    for skill_md in sorted((ROOT / "skills").glob("*/SKILL.md")):
        skill = skill_md.parent
        wanted = needed(skill_md)
        for rel in wanted:
            src, dst = ROOT / rel, skill / rel
            if check:
                if not dst.exists() or dst.read_bytes() != src.read_bytes():
                    print(f"stale: {dst.relative_to(ROOT)}")
                    problems += 1
            else:
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)
        for sub in ("references", "scripts"):
            d = skill / sub
            if not d.exists():
                continue
            for f in d.iterdir():
                rel = f"{sub}/{f.name}"
                if rel not in wanted:
                    if check:
                        print(f"extra: {f.relative_to(ROOT)}")
                        problems += 1
                    else:
                        f.unlink()
    if check:
        print("in sync" if not problems else f"{problems} problems: run python3 scripts/sync.py")
        return 1 if problems else 0
    print("synced")
    return 0


if __name__ == "__main__":
    sys.exit(main())
