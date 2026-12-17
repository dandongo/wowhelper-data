#!/usr/bin/env python3
"""Check data files against the formats in README.md. Stdlib only.

Checks _templates/, players/<login>/ and shared/. Exit 1 with one line per problem.
Run from the repo root: python tools/validate.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOPS = ["_templates", "players", "shared"]

COMMON = ["kind", "faction", "evidence", "verified", "by"]
JSON_KINDS = {
    "quest-fixes": ("quest-fix", ["quest_id", "name", "fix"]),
    "travel/inns": ("inn", ["zone", "town", "npc", "coords"]),
    "travel/flightpaths": ("flightpath", ["zone", "node", "npc", "coords"]),
}
MD_DIRS = {"routes": ["kind", "faction", "zone", "levels", "verified", "by"],
           "notes": ["kind", "topic", "verified", "by"]}
FIXES = {"xp", "giver", "turnin", "objective", "level", "prereq", "removed", "new", "other"}
NAME = re.compile(r"^(_TEMPLATE|[a-z0-9]+(-[a-z0-9]+)*)\.(json|md)$")
DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# things that must never be shared
PRIVATE = re.compile(r"WTF[\\/]+Account|SavedVariables[\\/]|\[Whisper\]|whispers:|password|api[_-]?key",
                     re.IGNORECASE)


def _coords(v):
    return (isinstance(v, list) and len(v) == 2 and all(isinstance(n, (int, float)) for n in v)
            and all(0 <= n <= 100 for n in v))


def check_json(path, rel_dir, errs):
    kind, fields = JSON_KINDS[rel_dir]
    try:
        d = json.loads(path.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errs.append(f"{path}: not valid JSON ({e})")
        return
    for f in COMMON + fields:
        if f not in d:
            errs.append(f"{path}: missing '{f}'")
    if d.get("kind") != kind:
        errs.append(f"{path}: kind must be '{kind}'")
    if d.get("faction") not in ("Alliance", "Horde", "Both"):
        errs.append(f"{path}: faction must be Alliance, Horde or Both")
    if "verified" in d and not DATE.match(str(d["verified"])):
        errs.append(f"{path}: verified must be YYYY-MM-DD")
    if "coords" in d and not _coords(d["coords"]):
        errs.append(f"{path}: coords must be [x, y] map percentages")
    if kind == "quest-fix":
        if not isinstance(d.get("quest_id"), int):
            errs.append(f"{path}: quest_id must be a number")
        fx = d.get("fix")
        if not isinstance(fx, list) or not fx or not set(fx) <= FIXES:
            errs.append(f"{path}: fix must be a list from {sorted(FIXES)}")
        elif path.stem != "_TEMPLATE" and not path.name.startswith(f"{d.get('quest_id')}-"):
            errs.append(f"{path}: file name must start with '<quest_id>-'")


def check_md(path, rel_dir, errs):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text.replace("\r\n", "\n"), re.S)
    if not m:
        errs.append(f"{path}: needs front matter between --- lines")
        return
    keys = {ln.split(":", 1)[0].strip() for ln in m.group(1).splitlines() if ":" in ln}
    for f in MD_DIRS[rel_dir]:
        if f not in keys:
            errs.append(f"{path}: front matter missing '{f}'")


def _files():
    """Yield (path, base) where base is the folder the kind dirs live under."""
    for top in TOPS:
        t = ROOT / top
        if not t.exists():
            continue
        for path in sorted(t.rglob("*")):
            if path.is_dir() or path.name in ("README.md", ".gitkeep"):
                continue
            if top == "players":
                rel = path.relative_to(t).parts
                if len(rel) < 2:
                    yield path, None
                    continue
                yield path, t / rel[0]
            else:
                yield path, t


def main():
    errs = []
    for path, base in _files():
        if base is None:
            errs.append(f"{path}: put files in players/<your-login>/<kind>/")
            continue
        if base.parent.name == "players" and base.name != base.name.lower():
            errs.append(f"{base}: player folder must be your GitHub login in lowercase")
        rel_dir = path.parent.relative_to(base).as_posix()
        if not NAME.match(path.name):
            errs.append(f"{path}: file name must be lowercase words joined by '-'")
        if path.stat().st_size > 64_000:
            errs.append(f"{path}: over 64 KB; split it or trim it")
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            errs.append(f"{path}: must be UTF-8 text")
            continue
        if PRIVATE.search(text):
            errs.append(f"{path}: looks like it holds private data (account path, whisper, secret)")
        if rel_dir in JSON_KINDS and path.suffix == ".json":
            check_json(path, rel_dir, errs)
        elif rel_dir in MD_DIRS and path.suffix == ".md":
            check_md(path, rel_dir, errs)
        else:
            errs.append(f"{path}: unexpected place or type; see README.md")
    for e in errs:
        print(e)
    print(f"{'FAIL' if errs else 'OK'}: {len(errs)} problem(s)")
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
