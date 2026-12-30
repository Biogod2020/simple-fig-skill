"""Check an optional editorial map for a multi-figure paper revision.

Only checks the declarations supplied in three TSVs. It cannot inspect art, judge
importance, decide whether claims are true, or infer a target panel count.
"""

from __future__ import annotations

import argparse
import csv
import json
import re
import sys
from collections.abc import Iterator
from pathlib import Path
from statistics import median

TIERS = {"F": "main", "E": "extended", "S": "supplement"}
ROLES = {"core", "boundary", "context", "check", "redundant"}
Inventories = dict[str, dict[str, int]]


def _rows(path: Path, fields: tuple[str, ...]) -> Iterator[tuple[str, dict[str, str]]]:
    with path.open(encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source, delimiter="\t")
        names = reader.fieldnames or []
        if len(names) != len(set(names)) or not set(fields) <= set(names):
            raise ValueError(f"{path.name} requires unique columns including {', '.join(fields)}")
        for row in reader:
            where = f"{path.name} line {reader.line_num}"
            if None in row or any(not (row[k] or "").strip() for k in fields):
                raise ValueError(f"{where} has extra cells or a missing required value")
            yield where, {k: row[k].strip() for k in fields}


def _inventory(path: Path) -> Inventories:
    figures = {}
    for at, row in _rows(path, ("figure", "panels", "windows", "claim")):
        key = row["figure"]
        if not re.fullmatch(r"[FES][1-9]\d*", key) or key in figures:
            raise ValueError(f"{at} has a duplicate or invalid figure {key}")
        panels = row["panels"]
        if not re.fullmatch(r"[a-z]+|\*", panels) or len(panels) != len(set(panels)):
            raise ValueError(f"{at} needs unique lowercase panel letters or a single *")
        values = row["windows"].split()
        if len(values) != len(panels) or any(not v.isdecimal() for v in values):
            raise ValueError(f"{at} needs one non-negative integer per panel, in order")
        figures[key] = {key + letter: int(n) for letter, n in zip(panels, values, strict=True)}
    if not figures:
        raise ValueError(f"{path.name} has no figures")
    return figures


def _describe(figures: Inventories) -> dict:
    result = {}
    for tier, name in TIERS.items():
        group = [p for k, p in figures.items() if k.startswith(tier)]
        if group:
            metrics = {
                "panels": [len(p) for p in group],
                "quantitative_panels": [sum(x > 0 for x in p.values()) for p in group],
                "windows": [sum(p.values()) for p in group],
            }
            result[name] = {
                "figures": len(group),
                "totals": {k: sum(x) for k, x in metrics.items()},
                "per_figure_medians": {k: median(x) for k, x in metrics.items()},
            }
    return result


def check_map(before: Path, after: Path, moves: Path, *, main_count: int | None = None) -> dict:
    """Reject broken handoffs and report descriptive counts for the declared scope."""
    old = _inventory(before)
    new = _inventory(after)
    if main_count is not None:
        if main_count < 1:
            raise ValueError("The requested main figure count must be positive")
        numbers = sorted(int(key[1:]) for key in new if key.startswith("F"))
        if len(numbers) != main_count or numbers[-1] != main_count:
            found = ", ".join(f"F{number}" for number in numbers) or "none"
            raise ValueError(f"Expected main figures F1 through F{main_count}, found {found}")
    sources = {item for panels in old.values() for item in panels}
    targets = {item for panels in new.values() for item in panels}
    seen: set[str] = set()
    used: set[str] = set()
    core: set[str] = set()
    omissions: list[str] = []
    additions = 0
    fields = ("before", "after", "role", "anchor", "reason")
    for at, row in _rows(moves, fields):
        source, dest, role, anchor = (row[k] for k in fields[:4])
        if role not in ROLES:
            raise ValueError(f"{at} has unknown role {role}")
        if source == "+":
            additions += 1
        elif source not in sources or source in seen:
            raise ValueError(f"{at} has unknown or repeated source {source}")
        else:
            seen.add(source)
        if role == "redundant":
            if source == "+" or dest != "-" or anchor != "-":
                raise ValueError(f"{at} can omit only a redundant old panel using - in both cells")
            omissions.append(source)
            continue
        if anchor not in new or not anchor.startswith("F"):
            raise ValueError(f"{at} needs a valid new main figure as its anchor")
        items = dest.split()
        if len(items) != len(set(items)) or not set(items) <= targets:
            raise ValueError(f"{at} has unknown or repeated destination in {dest}")
        if role in {"core", "boundary"} and not set(items).intersection(new[anchor]):
            raise ValueError(f"{at} must keep {role} evidence visible on {anchor}")
        if role == "core":
            core.add(anchor)
        used.update(items)

    for message, missing in [
        ("Missing old panels", sources - seen),
        ("Unexplained new panels", targets - used),
        ("Main figures missing core evidence", {f for f in new if f.startswith("F")} - core),
    ]:
        if missing:
            raise ValueError(f"{message} {', '.join(sorted(missing))}")
    return {
        "before": _describe(old),
        "after": _describe(new),
        "old_panels_accounted_for": len(seen),
        "new_panels_accounted_for": len(used),
        "new_evidence_rows": additions,
        "declared_omissions": omissions,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("before", "after", "moves"):
        parser.add_argument(key, type=Path)
    parser.add_argument(
        "--main-count",
        type=int,
        help="Check the complete new main sequence F1 to FN for an explicit author request.",
    )
    args = parser.parse_args()
    try:
        report = check_map(args.before, args.after, args.moves, main_count=args.main_count)
    except (ValueError, OSError, csv.Error) as error:
        print(error, file=sys.stderr)
        return 1
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
