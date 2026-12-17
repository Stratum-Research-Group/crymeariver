#!/usr/bin/env python3
"""crymeariver label gate.

Fails when an item's in-file label disagrees with its identity.

Identity is the filename number (c<NNNN>_*.py / .sage), cross-checked against
`renumber-map.csv` and `challenges/registry.py`. The docstring is evidence, never
identity: a label that disagrees is the defect this gate exists to catch.

Two label classes are checked separately, because they have different owners:

  docstring  the leading C-number of the first non-empty docstring line
  banner     the leading C-number of a print() banner / PASS line

Run from the repo root:

    python3 crymeariver_label_gate.py                 # human-readable
    python3 crymeariver_label_gate.py --json          # machine-readable
    python3 crymeariver_label_gate.py --root /path/to/repo

Exit codes:
    0  every checked label agrees and the registry reconciles
    1  at least one disagreement, or the registry does not reconcile
    2  the repo layout could not be read (missing challenges/ or renumber-map.csv)

Banner disagreements are reported but do not fail the run unless --strict-banner
is passed. They are a separate class: rewriting them changes printed console
output, so they are fixed on their own schedule, not with the docstring pass.
"""

from __future__ import annotations

import argparse
import ast
import collections
import csv
import json
import re
import sys
from pathlib import Path

FILE_RE = re.compile(r"^c(\d+)([a-z]?)_(.+)\.(py|sage)$")
LEAD_LABEL_RE = re.compile(r"^\s*(?:[rRuUbBfF]{0,2})?[\"']{0,3}\s*C(\d{1,4})(?!\d)")
ANY_LABEL_RE = re.compile(r"\bC(\d{1,4})\b")
TIER_ORDER = ("easy", "medium", "hard", "advanced", "extra")


def _first_nonempty_line(text: str) -> tuple[int, str]:
    for i, line in enumerate(text.splitlines()):
        if line.strip():
            return i, line
    return -1, ""


def _banner_text(node: ast.AST) -> str | None:
    """Leading literal text of a print() argument, or None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.JoinedStr):
        out = []
        for part in node.values:
            if isinstance(part, ast.Constant) and isinstance(part.value, str):
                out.append(part.value)
            else:
                out.append("\x00")
        return "".join(out)
    return None


def scan_banners(tree: ast.AST) -> list[tuple[int, int]]:
    """(lineno, leading C-number) for every print() whose first literal starts with C<n>."""
    found: list[tuple[int, int]] = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"):
            continue
        for arg in node.args:
            text = _banner_text(arg)
            if text is None:
                continue
            m = LEAD_LABEL_RE.match(text)
            if m:
                found.append((node.lineno, int(m.group(1))))
            break
    return found


def scan_mentions(tree: ast.AST, own: int) -> set[int]:
    """C-numbers mentioned anywhere in print literals, excluding the item's own."""
    seen: set[int] = set()
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"):
            continue
        for arg in node.args:
            text = _banner_text(arg)
            if text is None:
                continue
            for m in ANY_LABEL_RE.finditer(text):
                n = int(m.group(1))
                if n != own:
                    seen.add(n)
    return seen


def load_map(root: Path) -> tuple[list[dict], list[str]]:
    path = root / "renumber-map.csv"
    if not path.exists():
        raise FileNotFoundError(path)
    rows = list(csv.DictReader(path.open(encoding="utf-8", newline="")))
    problems: list[str] = []
    if not rows:
        problems.append("renumber-map.csv has no rows")
        return rows, problems

    needed = {"old_id", "new_id", "block", "tier", "script", "new_script"}
    missing = needed - set(rows[0])
    if missing:
        problems.append(f"renumber-map.csv missing columns: {sorted(missing)}")

    new_ids: collections.Counter[str] = collections.Counter()
    old_ids: collections.Counter[str] = collections.Counter()
    by_block: dict[str, list[int]] = collections.OrderedDict()
    for i, row in enumerate(rows, start=2):
        nid = (row.get("new_id") or "").strip().upper()
        m = re.fullmatch(r"C(\d{1,4})", nid)
        if not m:
            problems.append(f"renumber-map.csv:{i} new_id {nid!r} is not C<number>")
            continue
        num = int(m.group(1))
        new_ids[nid] += 1
        old_ids[(row.get("old_id") or "").strip().upper()] += 1
        tier = (row.get("tier") or "").strip()
        if tier not in TIER_ORDER:
            problems.append(f"renumber-map.csv:{i} {nid} tier {tier!r} not in {TIER_ORDER}")
        block = (row.get("block") or "").strip().upper()
        if not block:
            problems.append(f"renumber-map.csv:{i} {nid} has no block")
        else:
            by_block.setdefault(block, []).append(num)
        script = (row.get("new_script") or "").strip()
        if not script:
            problems.append(f"renumber-map.csv:{i} {nid} has no new_script")
            continue
        fname = Path(script).name
        fm = FILE_RE.match(fname)
        if not fm:
            problems.append(f"renumber-map.csv:{i} {nid} new_script {fname!r} is not c<NNNN>_*.py/.sage")
        elif int(fm.group(1)) != num:
            problems.append(
                f"renumber-map.csv:{i} {nid} points at {fname} (number {fm.group(1)})"
            )
        if not (root / script).exists():
            problems.append(f"renumber-map.csv:{i} {nid} new_script {script} does not exist")

    for nid, count in new_ids.items():
        if count > 1:
            problems.append(f"renumber-map.csv duplicate new_id {nid} ({count} rows)")
    for oid, count in old_ids.items():
        if oid and count > 1:
            problems.append(f"renumber-map.csv duplicate old_id {oid} ({count} rows)")

    expected = 1
    for block, nums in by_block.items():
        if nums != sorted(nums):
            problems.append(f"block {block} numbers are not ascending")
        if nums[0] != expected:
            problems.append(f"block {block} starts at C{nums[0]}, expected C{expected}")
        gaps = [n for n in range(nums[0], nums[-1] + 1) if n not in set(nums)]
        if gaps:
            problems.append(f"block {block} has gaps at {gaps[:5]}")
        expected = nums[-1] + 1
    return rows, problems


def registry_entries(root: Path) -> tuple[dict[str, str], str | None]:
    """id -> script from challenges.registry, or ({}, error)."""
    sys.path.insert(0, str(root))
    try:
        from challenges.registry import discover_challenges  # type: ignore
    except Exception as exc:  # noqa: BLE001
        return {}, f"challenges.registry could not be imported: {exc!r}"
    try:
        entries = discover_challenges(root / "challenges")
    except Exception as exc:  # noqa: BLE001
        return {}, f"challenges.registry.discover_challenges failed: {exc!r}"
    return {e.id: e.script for e in entries}, None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="repository root (default: current directory)")
    ap.add_argument("--strict-banner", action="store_true", help="treat banner-label disagreements as failures")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    ch = root / "challenges"
    if not ch.is_dir():
        print(f"LABEL-GATE ERROR: {ch} not found", file=sys.stderr)
        return 2
    try:
        map_rows, map_problems = load_map(root)
    except FileNotFoundError as exc:
        print(f"LABEL-GATE ERROR: {exc}", file=sys.stderr)
        return 2

    files = sorted(
        (p for p in ch.iterdir() if p.is_file() and FILE_RE.match(p.name)),
        key=lambda p: (int(FILE_RE.match(p.name).group(1)), p.name),  # type: ignore[union-attr]
    )
    if not files:
        print(f"LABEL-GATE FAIL: 0 files matched c<NNNN>_*.py|.sage under {ch}", file=sys.stderr)
        return 1

    doc_checked = doc_labelled = doc_ok = 0
    doc_unlabelled: list[str] = []
    doc_bad: list[dict] = []
    banner_labelled = banner_ok = banner_sites = 0
    banner_bad: list[dict] = []
    mention_only: list[dict] = []
    parse_errors: list[str] = []
    disk_ids: dict[str, str] = {}

    for path in files:
        m = FILE_RE.match(path.name)
        assert m is not None
        num = int(m.group(1))
        disk_ids[f"C{num}{m.group(2).upper()}"] = f"challenges/{path.name}"
        doc_checked += 1
        src = path.read_text(encoding="utf-8")
        try:
            tree = ast.parse(src, filename=str(path))
        except SyntaxError as exc:
            parse_errors.append(f"{path.name}: {exc}")
            continue
        doc = ast.get_docstring(tree) or ""
        idx, line = _first_nonempty_line(doc)
        if idx < 0:
            doc_unlabelled.append(path.name)
        else:
            lm = LEAD_LABEL_RE.match(line)
            if not lm:
                doc_unlabelled.append(path.name)
            else:
                doc_labelled += 1
                if int(lm.group(1)) == num:
                    doc_ok += 1
                else:
                    doc_bad.append(
                        {
                            "script": f"challenges/{path.name}",
                            "id": f"C{num}",
                            "doc_label": f"C{int(lm.group(1))}",
                            "line": (tree.body[0].lineno + idx) if tree.body else idx + 1,
                        }
                    )
        banners = scan_banners(tree)
        if banners:
            banner_labelled += 1
            banner_sites += len(banners)
            wrong = [(ln, lab) for ln, lab in banners if lab != num]
            if not wrong:
                banner_ok += 1
            else:
                banner_bad.append(
                    {
                        "script": f"challenges/{path.name}",
                        "id": f"C{num}",
                        "banner_labels": [f"C{lab}" for _, lab in wrong],
                        "lines": [ln for ln, _ in wrong],
                        "banner_count": len(banners),
                    }
                )
        mentions = scan_mentions(tree, num)
        if mentions:
            mention_only.append(
                {"script": f"challenges/{path.name}", "id": f"C{num}", "mentions": sorted(f"C{x}" for x in mentions)}
            )

    registry_ids, reg_error = registry_entries(root)
    registry_problems: list[str] = []
    if reg_error:
        registry_problems.append(reg_error)
    else:
        disk_set, reg_set = set(disk_ids), set(registry_ids)
        for missing in sorted(disk_set - reg_set):
            registry_problems.append(f"{missing} on disk but not discovered by challenges/registry.py")
        for extra in sorted(reg_set - disk_set):
            registry_problems.append(f"{extra} discovered by challenges/registry.py but no file on disk")
        for cid in sorted(disk_set & reg_set):
            if registry_ids[cid] != disk_ids[cid]:
                registry_problems.append(
                    f"{cid} registry points at {registry_ids[cid]}, disk has {disk_ids[cid]}"
                )

    problems = list(map_problems) + registry_problems + parse_errors
    doc_fail = bool(doc_bad) or bool(parse_errors)
    banner_fail = bool(banner_bad) and args.strict_banner
    failed = bool(problems) or doc_fail or banner_fail

    if args.json:
        print(
            json.dumps(
                {
                    "root": str(root),
                    "files_checked": doc_checked,
                    "registry_rows": len(map_rows),
                    "registry_entries": len(registry_ids),
                    "docstring": {
                        "labelled": doc_labelled,
                        "match": doc_ok,
                        "mismatch": len(doc_bad),
                        "unlabelled": len(doc_unlabelled),
                        "examples": doc_bad[:20],
                    },
                    "banner": {
                        "files_with_leading_banner": banner_labelled,
                        "banner_sites": banner_sites,
                        "match": banner_ok,
                        "mismatch_files": len(banner_bad),
                        "examples": banner_bad[:20],
                        "mention_only_files": len(mention_only),
                    },
                    "registry_problems": problems,
                    "failed": failed,
                },
                indent=2,
            )
        )
        return 1 if failed else 0

    print(f"LABEL GATE  root={root}")
    print(f"  files checked                    {doc_checked}")
    print(f"  registry rows (renumber-map.csv) {len(map_rows)}")
    print(f"  registry entries (registry.py)   {len(registry_ids)}")
    print()
    print("  docstring label (identity = filename number)")
    print(f"    files checked                  {doc_checked}")
    print(f"    carried a leading C-label      {doc_labelled}")
    print(f"    matched the filename           {doc_ok}")
    print(f"    disagreed                      {len(doc_bad)}")
    print(f"    carried no leading C-label     {len(doc_unlabelled)}")
    print()
    print("  banner / PASS label (separate class, does not fail unless --strict-banner)")
    print(f"    files with a leading C-banner  {banner_labelled}")
    print(f"    banner sites checked           {banner_sites}")
    print(f"    matched the filename           {banner_ok}")
    print(f"    disagreed                      {len(banner_bad)} files")
    print(f"    files that only mention C-ids  {len(mention_only)}")
    print()
    if problems:
        print(f"  registry problems ({len(problems)}):")
        for p in problems[:25]:
            print(f"    - {p}")
        if len(problems) > 25:
            print(f"    ... {len(problems) - 25} more")
        print()
    if doc_bad:
        print(f"  docstring disagreements ({len(doc_bad)}), first 15:")
        for b in doc_bad[:15]:
            print(f"    {b['script']}:{b['line']}  says {b['doc_label']}, identity {b['id']}")
        print()
    if doc_unlabelled:
        print(f"  unlabelled items ({len(doc_unlabelled)}): {doc_unlabelled[:10]}")
        print()
    if banner_bad:
        print(f"  banner disagreements ({len(banner_bad)} files), first 10:")
        for b in banner_bad[:10]:
            where = ",".join(str(x) for x in b["lines"][:3])
            what = ",".join(b["banner_labels"][:3])
            print(f"    {b['script']}:{where}  prints {what}, identity {b['id']}")
        print()

    if failed:
        print("LABEL-GATE FAIL")
        return 1
    print("LABEL-GATE PASS" + ("" if not banner_bad else f" (with {len(banner_bad)} banner warnings)"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
