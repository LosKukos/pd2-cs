"""Helpers for translating from the English originals.

Get the originals first (they are not part of this repository):
    git clone --depth 1 https://github.com/Parapando/Payday-2-UA ../payday-en

Then:
    python3 tools/translate.py status
    python3 tools/translate.py todo menu.csv --prefix menu_pp
    python3 tools/translate.py apply batch.txt menu.json
"""
import argparse
import csv
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / ".work" / "todo.json"
HAS_TEXT = re.compile("[A-Za-z]{3}")
PLACEHOLDER = re.compile(r"\$[A-Za-z_]+;?")


def translated():
    keys = set()
    for path in (ROOT / "loc").glob("*.json"):
        keys |= set(json.loads(path.read_text(encoding="utf-8")))
    return keys


def originals(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        for row in csv.reader(handle):
            if len(row) > 1 and HAS_TEXT.search(row[1]):
                yield row[0], row[1]


def status(args):
    done = translated()
    print(f"{'file':32} {'done':>7} {'total':>7}")
    for path in sorted(args.source.glob("*.csv")):
        keys = [key for key, _ in originals(path)]
        if keys:
            print(f"{path.name:32} {sum(k in done for k in keys):7} {len(keys):7}")


def todo(args):
    done = translated()
    groups = {}
    for key, text in originals(args.source / args.file):
        if key not in done and key.startswith(args.prefix):
            groups.setdefault(text, []).append(key)
    rows = list(groups.items())
    WORK.parent.mkdir(exist_ok=True)
    WORK.write_text(json.dumps(rows), encoding="utf-8")
    print(f"# {len(rows)} unique strings", file=sys.stderr)
    size = 0
    for index in range(args.start, len(rows)):
        text = rows[index][0].replace("\r", "").replace("\n", "\\n")
        print(f"{index}|{text}")
        size += len(text)
        if size > args.chars:
            break


def strip_diacritics(text):
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def apply(args):
    """Merge "index|translation" lines into a file in loc/. Skipped indexes stay English."""
    rows = json.loads(WORK.read_text(encoding="utf-8"))
    target = ROOT / "loc" / args.target
    data = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {}
    errors = []
    count = 0
    for line in args.batch.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        number, text = line.split("|", 1)
        english, keys = rows[int(number)]
        text = strip_diacritics(text.replace("\\n", "\n"))
        if english.endswith(" ") and not text.endswith(" "):
            text += " "
        if sorted(PLACEHOLDER.findall(english)) != sorted(PLACEHOLDER.findall(text)):
            errors.append(f"{number}: placeholders differ from the original")
        # A very different length usually means a skipped sentence or a shifted index.
        if len(english) > 60 and not 0.6 < len(text) / len(english) < 1.6:
            errors.append(f"{number}: suspicious length ({len(text)} vs {len(english)})")
        for key in keys:
            data[key] = text
            count += 1
    if errors:
        sys.exit("\n".join(errors))
    target.write_text(json.dumps(data, indent="\t", ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {count} strings to loc/{args.target}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--source", type=Path, default=ROOT.parent / "payday-en" / "Crowdin" / "source")
    commands = parser.add_subparsers(required=True)

    commands.add_parser("status", help="translated strings per source file").set_defaults(run=status)

    command = commands.add_parser("todo", help="list untranslated strings")
    command.add_argument("file", help="source CSV, e.g. menu.csv")
    command.add_argument("--prefix", default="", help="only IDs starting with this")
    command.add_argument("--start", type=int, default=0)
    command.add_argument("--chars", type=int, default=15000)
    command.set_defaults(run=todo)

    command = commands.add_parser("apply", help="merge translations of the last todo list")
    command.add_argument("batch", type=Path)
    command.add_argument("target", help="file in loc/, e.g. menu.json")
    command.set_defaults(run=apply)

    args = parser.parse_args()
    args.run(args)


if __name__ == "__main__":
    main()
