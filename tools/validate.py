"""Check that translation files are valid and have no duplicate string IDs."""
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parent.parent
errors = []
DIACRITICS = set("áčďéěíňóřšťúůýžÁČĎÉĚÍŇÓŘŠŤÚŮÝŽ")
seen = {}


def no_duplicates(pairs):
    keys = [key for key, _ in pairs]
    for key in sorted({k for k in keys if keys.count(k) > 1}):
        errors.append(f"duplicate key in one file: {key}")
    return dict(pairs)


version = json.loads((root / "mod.txt").read_text(encoding="utf-8"))["version"]
if f"## {version} " not in (root / "CHANGELOG.md").read_text(encoding="utf-8"):
    errors.append(f"CHANGELOG.md has no entry for version {version}")

lua = (root / "lua/localization.lua").read_text(encoding="utf-8")
listed = set(re.findall(r'"([\w-]+\.json)"', lua))
present = {p.name for p in (root / "loc").glob("*.json")}
if listed != present:
    errors.append(f"lua file list {sorted(listed)} != loc/ {sorted(present)}")

for path in sorted((root / "loc").glob("*.json")):
    try:
        data = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=no_duplicates)
    except (ValueError, UnicodeDecodeError) as exc:
        errors.append(f"{path.name}: {exc}")
        continue
    for key, value in data.items():
        if not isinstance(value, str):
            errors.append(f"{path.name}: {key} is not a string")
        elif DIACRITICS & set(value):
            errors.append(f"{path.name}: {key} has diacritics, the game font cannot show them")
        if key in seen:
            errors.append(f"{key} is in both {seen[key]} and {path.name}")
        seen[key] = path.name

if errors:
    sys.exit("\n".join(errors))
print(f"OK: {len(seen)} strings")
