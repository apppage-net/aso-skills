#!/usr/bin/env python3
"""Validate the skills: frontmatter, names, descriptions, links, manifests and evals.

  python3 scripts/validate.py
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
KNOWN_TOOLS = {
    "search_apps", "get_app", "find_alternatives", "browse_category", "get_app_reviews", "get_app_privacy",
    "get_developer_apps", "list_my_sites", "get_site", "check_subdomain", "create_site", "update_site",
    "get_page", "generate_page", "set_page", "set_app_ads_txt", "refresh_site_from_store", "get_modules",
    "set_module", "add_changelog_entry", "post_status_incident", "resolve_status_incident", "set_remote_config",
    "get_feedback", "set_app_links", "get_plan", "set_custom_domain",
}
errors = []


def err(msg):
    errors.append(msg)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None
    fm, key, buf = {}, None, []
    for line in m.group(1).splitlines():
        top = re.match(r"^([a-z_]+):\s*(.*)$", line)
        if top:
            if key:
                fm[key] = " ".join(buf).strip()
            key, buf = top.group(1), [top.group(2).strip(">-| ")]
        elif key:
            buf.append(line.strip())
    if key:
        fm[key] = " ".join(buf).strip()
    return fm


skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
names = set()
for path in skills:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm is None:
        err(f"{rel}: no frontmatter")
        continue
    name = fm.get("name", "")
    names.add(name)
    if name != path.parent.name:
        err(f"{rel}: name '{name}' does not match folder")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        err(f"{rel}: invalid name '{name}'")
    desc = fm.get("description", "")
    if not 80 <= len(desc) <= 1024:
        err(f"{rel}: description is {len(desc)} characters (80-1024)")
    if len(text.splitlines()) > 500:
        err(f"{rel}: over 500 lines; move detail to references/")
    for link in re.findall(r"\]\(((?:references|scripts)/[^)#]+)\)", text):
        if not (path.parent / link).exists():
            err(f"{rel}: broken link {link} (run scripts/sync.py)")
    for tool in re.findall(r"`([a-z_]+)`", text):
        if tool.startswith(("get_", "set_", "search_", "find_", "browse_", "list_", "check_", "create_", "generate_", "add_", "refresh_")) and tool not in KNOWN_TOOLS:
            err(f"{rel}: unknown tool `{tool}`")

router = (ROOT / "skills/aso/SKILL.md").read_text(encoding="utf-8")
for name in names - {"aso"}:
    if f"`{name}`" not in router:
        err(f"skills/aso/SKILL.md: router has no route to `{name}`")

for manifest in [".claude-plugin/plugin.json", ".claude-plugin/marketplace.json", ".mcp.json", "gemini-extension.json"]:
    try:
        json.loads((ROOT / manifest).read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"{manifest}: {e}")

for ev in sorted((ROOT / "evals").glob("*.json")):
    try:
        data = json.loads(ev.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        err(f"{ev.relative_to(ROOT)}: {e}")
        continue
    for case in data if isinstance(data, list) else [data]:
        for s in case.get("skills", []):
            if s not in names:
                err(f"{ev.relative_to(ROOT)}: unknown skill {s}")
        if not case.get("query") or not case.get("expected_behavior"):
            err(f"{ev.relative_to(ROOT)}: needs query and expected_behavior")

readme = (ROOT / "README.md").read_text(encoding="utf-8")
for name in names:
    if f"skills/{name}" not in readme:
        err(f"README.md: skill {name} is not listed")

for e in errors:
    print("ERROR", e)
print(f"{len(skills)} skills checked, {len(errors)} errors")
sys.exit(1 if errors else 0)
