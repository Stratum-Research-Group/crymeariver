#!/usr/bin/env python3
"""crymeariver label fix.

Rewrites the leading C-number of each item's first docstring line so it matches
the item's identity (the filename number). Nothing else on that line changes.

Dry run by default. Pass --apply to write.

    python3 crymeariver_label_fix.py                 # show the plan, write nothing
    python3 crymeariver_label_fix.py --apply         # rewrite the docstring labels
    python3 crymeariver_label_fix.py --check         # exit 1 if any label still disagrees
    python3 crymeariver_label_fix.py --root /path/to/repo --apply

Scope, deliberately:
  * only the first content line of the module docstring
  * only the C-number token at the start of that line
  * .py and .sage alike
  * printed banner / PASS labels are NOT touched here (they change console output
    and are fixed separately)

Idempotent: a file whose label already matches is left byte-identical.
Every rewrite is re-parsed and re-checked before it is written; a file that does
not verify is skipped and reported rather than written.
"""

from __future__ import annotations

import argparse
import ast
import json
import re
import sys
from pathlib import Path

FILE_RE = re.compile(r"^c(\d+)([a-z]?)_(.+)\.(py|sage)$")
LEAD_RE = re.compile(r"^(\s*(?:[rRuUbBfF]{0,2})?[\"']{0,3}\s*)C(\d{1,4})(?!\d)")


def _docstring_node(tree: ast.Module) -> ast.Expr | None:
    if not tree.body:
        return None
    first = tree.body[0]
    if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
        return first
    return None


def plan_file(path: Path) -> dict:
    """Return {status, ...} for one file. status: ok | change | nolabel | skip."""
    name = path.name
    m = FILE_RE.match(name)
    if not m:
        return {"script": name, "status": "skip", "reason": "not a c<NNNN>_*.py/.sage file"}
    num = int(m.group(1))
    src = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src, filename=str(name))
    except SyntaxError as exc:
        return {"script": name, "status": "skip", "reason": f"syntax error: {exc}"}
    node = _docstring_node(tree)
    if node is None:
        return {"script": name, "status": "skip", "reason": "no module docstring"}

    lines = src.splitlines(keepends=True)
    start = node.lineno - 1
    end = min(node.end_lineno or node.lineno, len(lines))
    for i in range(start, end):
        raw = lines[i]
        stripped = raw.strip()
        if not stripped or re.fullmatch(r"[rRuUbBfF]{0,2}[\"']{0,6}", stripped):
            continue
        lead = LEAD_RE.match(raw)
        if not lead:
            return {"script": name, "status": "nolabel", "line": i + 1, "text": raw.strip()[:80]}
        current = int(lead.group(2))
        if current == num:
            return {"script": name, "status": "ok", "line": i + 1, "label": f"C{current}"}
        new_line = raw[: lead.start(2) - 1] + f"C{num}" + raw[lead.end():]
        if new_line != lead.group(1) + f"C{num}" + raw[lead.end():]:
            return {"script": name, "status": "skip", "reason": "rewrite would touch more than the label token"}
        return {
            "script": name,
            "status": "change",
            "line": i + 1,
            "from": f"C{current}",
            "to": f"C{num}",
            "old_line": raw,
            "new_line": new_line,
            "index": i,
        }
    return {"script": name, "status": "skip", "reason": "docstring has no content line"}


def verify(new_src: str, num: int, name: str) -> tuple[bool, str]:
    try:
        tree = ast.parse(new_src, filename=name)
    except SyntaxError as exc:
        return False, f"re-parse failed: {exc}"
    node = _docstring_node(tree)
    if node is None:
        return False, "docstring disappeared"
    doc = node.value.value  # type: ignore[attr-defined]
    first = next((ln.strip() for ln in doc.splitlines() if ln.strip().lstrip("\"'").strip()), "")
    m = LEAD_RE.match(first)
    if not m:
        return False, "label not found after rewrite"
    if int(m.group(2)) != num:
        return False, f"label still reads C{m.group(2)}"
    return True, ""


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="repository root (default: current directory)")
    ap.add_argument("--apply", action="store_true", help="write the changes (default: dry run)")
    ap.add_argument("--check", action="store_true", help="exit 1 if any docstring label disagrees; write nothing")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--limit", type=int, default=0, help="show at most N planned changes (0 = all in the list, capped at 40)")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    ch = root / "challenges"
    if not ch.is_dir():
        print(f"LABEL-FIX ERROR: {ch} not found", file=sys.stderr)
        return 2

    files = sorted(
        (p for p in ch.iterdir() if p.is_file() and FILE_RE.match(p.name)),
        key=lambda p: (int(FILE_RE.match(p.name).group(1)), p.name),  # type: ignore[union-attr]
    )
    if not files:
        print(f"LABEL-FIX FAIL: 0 files matched under {ch}", file=sys.stderr)
        return 1

    plans = [plan_file(p) for p in files]
    by_status: dict[str, list[dict]] = {}
    for plan in plans:
        by_status.setdefault(plan["status"], []).append(plan)

    changed = by_status.get("change", [])
    written = 0
    write_errors: list[str] = []
    if args.apply and not args.check:
        for plan in changed:
            path = ch / plan["script"]
            src = path.read_text(encoding="utf-8")
            lines = src.splitlines(keepends=True)
            lines[plan["index"]] = plan["new_line"]
            new_src = "".join(lines)
            num = int(FILE_RE.match(plan["script"]).group(1))  # type: ignore[union-attr]
            ok, why = verify(new_src, num, plan["script"])
            if not ok:
                write_errors.append(f"{plan['script']}: {why}")
                continue
            path.write_text(new_src, encoding="utf-8")
            written += 1

    if args.json:
        print(
            json.dumps(
                {
                    "root": str(root),
                    "files_checked": len(files),
                    "applied": bool(args.apply and not args.check),
                    "written": written,
                    "changed": len(changed),
                    "already_correct": len(by_status.get("ok", [])),
                    "unlabelled": len(by_status.get("nolabel", [])),
                    "skipped": len(by_status.get("skip", [])),
                    "write_errors": write_errors,
                    "plan": [
                        {"script": c["script"], "line": c["line"], "from": c["from"], "to": c["to"]}
                        for c in changed[:200]
                    ],
                },
                indent=2,
            )
        )
        if args.check:
            return 1 if changed or by_status.get("nolabel") else 0
        return 1 if write_errors else 0

    mode = "APPLY" if (args.apply and not args.check) else ("CHECK" if args.check else "DRY RUN")
    print(f"LABEL FIX ({mode})  root={root}")
    print(f"  files checked            {len(files)}")
    print(f"  already correct          {len(by_status.get('ok', []))}")
    print(f"  to rewrite               {len(changed)}")
    print(f"  carried no leading label {len(by_status.get('nolabel', []))}")
    print(f"  skipped                  {len(by_status.get('skip', []))}")
    if args.apply and not args.check:
        print(f"  written                  {written}")
    for plan in by_status.get("nolabel", [])[:10]:
        print(f"    unlabelled {plan['script']}:{plan['line']}  {plan['text']!r}")
    for plan in by_status.get("skip", [])[:10]:
        print(f"    skipped    {plan['script']}: {plan['reason']}")
    for err in write_errors[:10]:
        print(f"    WRITE ERROR {err}")
    show = args.limit or 40
    if changed:
        print(f"  first {min(show, len(changed))} rewrites:")
        for plan in changed[:show]:
            print(f"    {plan['script']}:{plan['line']}  {plan['from']} -> {plan['to']}")
    if args.check:
        return 1 if changed or by_status.get("nolabel") else 0
    return 1 if write_errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
