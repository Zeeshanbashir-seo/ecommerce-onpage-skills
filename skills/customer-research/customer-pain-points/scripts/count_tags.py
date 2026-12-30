#!/usr/bin/env python3
"""Count tagged comments and rank doubts.

Usage: python3 count_tags.py tags.csv
Needs columns: id, source, type, issue, group, strength
  id        one per person, repeated across their rows
  type      starts with "doubt", "friction" or "unclear"
  group     the merged tag (falls back to issue if empty)
  strength  blocked, hesitated or asked
"""
import csv
import sys
from collections import defaultdict

LEVEL = {"asked": 1, "hesitated": 2, "blocked": 3}
NAME = {v: k for k, v in LEVEL.items()}
NEEDED = {"id", "source", "type", "issue", "group", "strength"}


def confidence(people, sources):
    if people >= 5:
        return "High" if sources >= 2 else "Medium"
    if people >= 3 and sources >= 2:
        return "Medium"
    return "Low"


def main(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [(h or "").strip().lower() for h in reader.fieldnames or []]
        missing = NEEDED - set(reader.fieldnames)
        if missing:
            sys.exit("Missing columns: " + ", ".join(sorted(missing)))
        rows = [{k: (v or "").strip() for k, v in r.items() if isinstance(v, (str, type(None)))} for r in reader]

    everyone = {r["id"] for r in rows if r["id"]}
    groups = defaultdict(lambda: {"people": {}, "sources": set()})
    for line, r in enumerate(rows, 2):
        kind = r["type"].lower().split(":")[0].split()[0] if r["type"] else ""
        strength = r["strength"].lower()
        name = (r["group"] or r["issue"]).lower()
        if not r["id"] or not name or kind not in ("doubt", "friction", "unclear"):
            sys.exit(f"Row {line}: needs an id, a type and a group or issue")
        if kind == "doubt" and strength not in LEVEL:
            sys.exit(f"Row {line}: strength must be blocked, hesitated or asked")
        g = groups[(kind, name)]
        # keep each person once, at their strongest level
        g["people"][r["id"]] = max(g["people"].get(r["id"], 0), LEVEL.get(strength, 0))
        if r["source"]:
            g["sources"].add(r["source"].lower())

    total = len(everyone)
    if not total:
        sys.exit("No comments found")
    print(f"People: {total}")
    if total < 200:
        print("Under 200 people: do not claim how common a doubt is among all buyers.")

    ranked, single = [], []
    for (kind, name), g in groups.items():
        if kind != "doubt":
            continue
        n = len(g["people"])
        # a level counts only when at least 2 people reach it
        level = next((l for l in (3, 2, 1) if sum(v >= l for v in g["people"].values()) >= 2), 0)
        at_level = sum(v >= level for v in g["people"].values()) if level else 0
        item = (level, at_level, n, len(g["sources"]), name)
        (ranked if level else single).append(item)
    ranked.sort(key=lambda x: (-x[0], -x[1], -x[2], -x[3], x[4]))

    print("\n| Rank | Doubt | Strength | People at that strength | People | Share | Sources | Confidence |")
    print("|---|---|---|---|---|---|---|---|")
    for i, (level, at, n, s, name) in enumerate(ranked, 1):
        print(f"| {i} | {name} | {NAME[level]} | {at} | {n} of {total} | {n / total:.0%} | {s} | {confidence(n, s)} |")

    if single:
        print("\nSmall signals (one person each): " + ", ".join(sorted(x[4] for x in single)))
    for kind in ("friction", "unclear"):
        found = sorted(((len(g["people"]), n) for (k, n), g in groups.items() if k == kind), key=lambda x: (-x[0], x[1]))
        if found:
            print(f"\n{kind.capitalize()}: " + ", ".join(f"{n} ({c})" for c, n in found))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
