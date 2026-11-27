"""Compare the exception list with what the rules produce on their own.

    python tools/check_exceptions.py              # summary
    python tools/check_exceptions.py --show 50    # also list 50 mismatches
    python tools/check_exceptions.py --redundant  # list entries the rules already get right

Entries the rules already reproduce are redundant: they can be removed from
data/exceptions.json without changing any output. Mismatches are either real
exceptions (names, English words) or hints for a new rule.
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from romanizer import convert, normalize_table  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--file", default=ROOT / "data" / "exceptions.json")
    ap.add_argument("--show", type=int, default=0, help="list N mismatches")
    ap.add_argument("--redundant", action="store_true", help="list redundant entries")
    args = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")

    table = normalize_table(json.loads(Path(args.file).read_text(encoding="utf-8")))
    same, diff = [], []
    for key, want in table.items():
        got = convert(key, exceptions={})
        (same if got == want else diff).append((key, want, got))

    print(f"entries:            {len(table)}")
    print(f"rules agree:        {len(same)}  (redundant entries)")
    print(f"rules differ:       {len(diff)}")
    if args.redundant:
        print("\n# redundant")
        for key, want, _ in same:
            print(f"{key}\t{want}")
    if args.show:
        print("\n# mismatches: word  exception  rules")
        for key, want, got in diff[: args.show]:
            print(f"{key}\t{want}\t{got}")


if __name__ == "__main__":
    main()
