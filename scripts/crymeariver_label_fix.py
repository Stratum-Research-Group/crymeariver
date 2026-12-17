#!/usr/bin/env python3
"""crymeariver label fix.

Two label classes, fixed separately because they have different owners:

  docstring  the leading C-number of the item's first docstring line
  banner     the leading C-number of a print() banner / PASS line

Both are rewritten to the item's identity, which is the filename number.
Nothing else changes: only the digits of that one token.

    python3 scripts/crymeariver_label_fix.py                 # docstring, dry run
    python3 scripts/crymeariver_label_fix.py --apply         # docstring, write
    python3 scripts/crymeariver_label_fix.py --banners       # banner, dry run
    python3 scripts/crymeariver_label_fix.py --banners --apply
    python3 scripts/crymeariver_label_fix.py --banners --check
    python3 scripts/crymeariver_label_fix.py --self-test     # controls, on a local clone

Scope rules
  * docstring: only the first content line of the module docstring, only the
    C-number token at the start of it
  * banner: only a print() whose first literal argument starts with C<digits>,
    and only that token
  * a banner is rewritten only when its number is provably this file's own
    earlier number, taken from git history (`git log --follow`). A number this
    file has never been named is treated as a cross-reference and left alone.
    With no readable history nothing is rewritten: unproven is not stale
  * .py and .sage alike
  * dry run by default, --apply writes, --check exits 1 if anything still
    disagrees
  * idempotent: a file already correct is not written
  * every rewrite is re-parsed and re-checked before the file is written; a
    file that does not verify is skipped and reported, not written
"""

from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

FILE_RE = re.compile(r"^c(\d+)([a-z]?)_(.+)\.(py|sage)$")
LEAD_RE = re.compile(r"^(\s*(?:[rRuUbBfF]{0,2})?[\"']{0,3}\s*)C(\d{1,4})(?!\d)")
ANY_ID_RE = re.compile(r"\bC(\d{1,4})\b")


# ---------------------------------------------------------------- discovery

def challenge_files(ch: Path) -> list[Path]:
    files = [p for p in ch.iterdir() if p.is_file() and FILE_RE.match(p.name)]
    return sorted(files, key=lambda p: (int(FILE_RE.match(p.name).group(1)), p.name))  # type: ignore[union-attr]


def _docstring_node(tree: ast.Module) -> ast.Expr | None:
    if not tree.body:
        return None
    first = tree.body[0]
    if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
        return first
    return None


def _print_literal_texts(tree: ast.Module) -> list[tuple[ast.AST, str]]:
    """(literal node, its text) for each print()'s first literal argument."""
    out: list[tuple[ast.AST, str]] = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "print"):
            continue
        for arg in node.args:
            if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                out.append((arg, arg.value))
            elif isinstance(arg, ast.JoinedStr):
                text = "".join(
                    p.value if isinstance(p, ast.Constant) and isinstance(p.value, str) else "\x00"
                    for p in arg.values
                )
                out.append((arg, text))
            break
    return out


_HISTORY_CACHE: dict[tuple[str, str], set[int] | None] = {}


def history_numbers(root: Path, name: str) -> set[int] | None:
    """Every number this file has ever been named under, from git history.

    None means the history could not be read (no git, or the file is untracked),
    in which case no banner is rewritten: a label is only rewritten when it is
    provably this item's own earlier number.
    """
    key = (str(root), name)
    if key in _HISTORY_CACHE:
        return _HISTORY_CACHE[key]
    try:
        proc = subprocess.run(
            ["git", "-C", str(root), "log", "--follow", "--name-only", "--format=", "--", f"challenges/{name}"],
            capture_output=True,
            text=True,
            timeout=60,
        )
    except (OSError, subprocess.SubprocessError):
        _HISTORY_CACHE[key] = None
        return None
    if proc.returncode != 0:
        _HISTORY_CACHE[key] = None
        return None
    nums: set[int] = set()
    for line in proc.stdout.splitlines():
        m = re.match(r"^challenges/c(\d+)[a-z]?_", line.strip())
        if m:
            nums.add(int(m.group(1)))
    result = nums or None
    _HISTORY_CACHE[key] = result
    return result


# ---------------------------------------------------------------- planning

def plan_docstring(path: Path, num: int) -> dict:
    src = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src, filename=path.name)
    except SyntaxError as exc:
        return {"script": path.name, "class": "docstring", "status": "skip", "reason": f"syntax error: {exc}"}
    node = _docstring_node(tree)
    if node is None:
        return {"script": path.name, "class": "docstring", "status": "skip", "reason": "no module docstring"}
    lines = src.splitlines(keepends=True)
    start, end = node.lineno - 1, min(node.end_lineno or node.lineno, len(lines))
    for i in range(start, end):
        raw = lines[i]
        stripped = raw.strip()
        if not stripped or re.fullmatch(r"[rRuUbBfF]{0,2}[\"']{0,6}", stripped):
            continue
        lead = LEAD_RE.match(raw)
        if not lead:
            return {"script": path.name, "class": "docstring", "status": "nolabel", "line": i + 1, "text": stripped[:80]}
        current = int(lead.group(2))
        if current == num:
            return {"script": path.name, "class": "docstring", "status": "ok", "line": i + 1}
        return {
            "script": path.name,
            "class": "docstring",
            "status": "change",
            "line": i + 1,
            "from": f"C{current}",
            "to": f"C{num}",
            "index": i,
            "new_line": raw[: lead.start(2) - 1] + f"C{num}" + raw[lead.end():],
        }
    return {"script": path.name, "class": "docstring", "status": "skip", "reason": "docstring has no content line"}


def plan_banner(path: Path, num: int, root: Path | None = None) -> list[dict]:
    src = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src, filename=path.name)
    except SyntaxError as exc:
        return [{"script": path.name, "class": "banner", "status": "skip", "reason": f"syntax error: {exc}"}]
    lines = src.splitlines(keepends=True)
    candidates = []
    for node, text in _print_literal_texts(tree):
        lead = LEAD_RE.match(text)
        if lead and int(lead.group(2)) != num:
            candidates.append((node, int(lead.group(2))))
    if not candidates:
        return []
    hist = history_numbers(root, path.name) if root is not None else None
    plans: list[dict] = []
    for node, current in candidates:
        if hist is None:
            plans.append(
                {
                    "script": path.name,
                    "class": "banner",
                    "status": "unverified",
                    "line": node.lineno,
                    "from": f"C{current}",
                    "reason": "git history unavailable, so staleness cannot be proven",
                }
            )
            continue
        if current not in hist:
            plans.append(
                {
                    "script": path.name,
                    "class": "banner",
                    "status": "reference",
                    "line": node.lineno,
                    "from": f"C{current}",
                    "reason": f"never this file's own number (history {sorted(hist)}), so it is a cross-reference",
                }
            )
            continue
        first = node
        if isinstance(node, ast.JoinedStr):
            parts = [p for p in node.values if isinstance(p, ast.Constant) and isinstance(p.value, str)]
            if not parts:
                continue
            first = parts[0]
        if first.lineno is None or first.col_offset is None:
            continue
        line = lines[first.lineno - 1]
        seg = line[first.col_offset : (first.end_col_offset if first.end_lineno == first.lineno else len(line))]
        m = LEAD_RE.match(seg)
        if not m:
            plans.append(
                {
                    "script": path.name,
                    "class": "banner",
                    "status": "skip",
                    "line": node.lineno,
                    "reason": "label not locatable in source",
                }
            )
            continue
        digits_start = first.col_offset + m.start(2) - 1
        digits_end = first.col_offset + m.end(2)
        plans.append(
            {
                "script": path.name,
                "class": "banner",
                "status": "change",
                "line": first.lineno,
                "from": f"C{current}",
                "to": f"C{num}",
                "index": first.lineno - 1,
                "new_line": line[:digits_start] + f"C{num}" + line[digits_end:],
            }
        )
    return plans


def plan_all(root: Path, which: str) -> list[dict]:
    ch = root / "challenges"
    plans: list[dict] = []
    for path in challenge_files(ch):
        num = int(FILE_RE.match(path.name).group(1))  # type: ignore[union-attr]
        if which in ("docstring", "all"):
            plans.append(plan_docstring(path, num))
        if which in ("banner", "all"):
            plans.extend(plan_banner(path, num, root))
    return plans


# ---------------------------------------------------------------- verification

def verify_file(path: Path, num: int, which: str, root: Path) -> tuple[bool, str]:
    src = path.read_text(encoding="utf-8")
    try:
        tree = ast.parse(src, filename=path.name)
    except SyntaxError as exc:
        return False, f"re-parse failed: {exc}"
    if which in ("docstring", "all"):
        node = _docstring_node(tree)
        if node is None:
            return False, "docstring disappeared"
        doc = node.value.value  # type: ignore[attr-defined]
        first = next((ln.strip() for ln in doc.splitlines() if ln.strip().lstrip("\"'").strip()), "")
        m = LEAD_RE.match(first)
        if not m or int(m.group(2)) != num:
            return False, f"docstring label still reads C{m.group(2) if m else '?'}"
    if which in ("banner", "all"):
        wrong = [int(m.group(2)) for _n, t in _print_literal_texts(tree) if (m := LEAD_RE.match(t)) and int(m.group(2)) != num]
        if wrong:
            hist = history_numbers(root, path.name)
            for got in wrong:
                if hist is not None and got in hist:
                    return False, f"banner still reads C{got}"
    return True, ""


def apply_plans(root: Path, plans: list[dict], which: str) -> tuple[int, list[str]]:
    ch = root / "challenges"
    by_file: dict[str, list[dict]] = {}
    for plan in plans:
        if plan["status"] == "change":
            by_file.setdefault(plan["script"], []).append(plan)
    written = 0
    errors: list[str] = []
    for name, file_plans in by_file.items():
        path = ch / name
        src = path.read_text(encoding="utf-8")
        lines = src.splitlines(keepends=True)
        for plan in file_plans:
            lines[plan["index"]] = plan["new_line"]
        new_src = "".join(lines)
        num = int(FILE_RE.match(name).group(1))  # type: ignore[union-attr]
        with tempfile.NamedTemporaryFile("w", suffix=path.suffix, delete=False, encoding="utf-8") as fh:
            fh.write(new_src)
            tmp = Path(fh.name)
        try:
            ok, why = verify_file(tmp, num, which, root)
        finally:
            tmp.unlink(missing_ok=True)
        if not ok:
            errors.append(f"{name}: {why}")
            continue
        path.write_text(new_src, encoding="utf-8")
        written += 1
    return written, errors


# ---------------------------------------------------------------- self-test

def _gate_path(root: Path) -> Path:
    here = Path(__file__).resolve().parent / "crymeariver_label_gate.py"
    if here.exists():
        return here
    return root / "scripts" / "crymeariver_label_gate.py"


def _run_gate(root: Path, strict_banner: bool = False) -> tuple[int, str]:
    cmd = [sys.executable, str(_gate_path(root)), "--root", str(root)]
    if strict_banner:
        cmd.append("--strict-banner")
    proc = subprocess.run(cmd, capture_output=True, text=True)
    return proc.returncode, proc.stdout + proc.stderr


def _last_line(out: str, prefix: str) -> str:
    hits = [ln for ln in out.strip().splitlines() if ln.startswith(prefix)]
    return hits[-1] if hits else out.strip().splitlines()[-1] if out.strip() else ""


def self_test(root: Path) -> int:
    """Controls, run on a local clone: two must fail, two must stay untouched."""
    controls: list[tuple[str, bool, str]] = []
    tmp = Path(tempfile.mkdtemp(prefix="cry-label-selftest-"))
    work = tmp / "repo"
    try:
        clone = subprocess.run(
            ["git", "clone", "--local", "--quiet", str(root), str(work)],
            capture_output=True,
            text=True,
        )
        if clone.returncode != 0:
            controls.append(("local clone for the controls", False, clone.stderr.strip()[:200]))
            raise RuntimeError("clone failed")

        rc, out = _run_gate(work)
        controls.append(("baseline: gate passes on HEAD before any banner fix", rc == 0, _last_line(out, "LABEL-GATE")))

        # control 1: a corrupted docstring label must still fail the gate
        victim = work / "challenges" / "c22_differential_privacy_clip_norm_guard.py"
        original = victim.read_text(encoding="utf-8")
        lines = original.splitlines(keepends=True)
        for i, line in enumerate(lines):
            if LEAD_RE.match(line):
                lines[i] = LEAD_RE.sub(lambda m: m.group(1) + "C9999", line, count=1)
                break
        victim.write_text("".join(lines), encoding="utf-8")
        rc, out = _run_gate(work)
        controls.append(("control: a corrupted docstring label fails the gate", rc == 1, _last_line(out, "LABEL-GATE")))
        victim.write_text(original, encoding="utf-8")

        # control 2: a corrupted banner label must still fail --strict-banner
        victim = work / "challenges" / "c44_faest_vole_consistency_guard.py"
        original = victim.read_text(encoding="utf-8")
        target = None
        for node, text in _print_literal_texts(ast.parse(original)):
            if LEAD_RE.match(text):
                target = node
                break
        if target is None:
            controls.append(("control: a corrupted banner label fails --strict-banner", False, "no banner found to corrupt"))
        else:
            first = target
            if isinstance(target, ast.JoinedStr):
                first = [p for p in target.values if isinstance(p, ast.Constant) and isinstance(p.value, str)][0]
            lines = original.splitlines(keepends=True)
            line = lines[first.lineno - 1]
            m = LEAD_RE.match(line[first.col_offset :])
            lines[first.lineno - 1] = (
                line[: first.col_offset + m.start(2) - 1] + "C9999" + line[first.col_offset + m.end(2) :]
            )
            victim.write_text("".join(lines), encoding="utf-8")
            rc, out = _run_gate(work, strict_banner=True)
            controls.append(("control: a corrupted banner label fails --strict-banner", rc == 1, _last_line(out, "LABEL-GATE")))
            victim.write_text(original, encoding="utf-8")

        # control 3: a banner whose number was never this file's name is a reference, not a label
        victim = work / "challenges" / "c1151_chain_zk_rollup_l2_bridge_drain.py"
        original = victim.read_text(encoding="utf-8")
        injected = original.replace("def main():", 'def main():\n    print("C601 stage 1 alias note")', 1)
        if injected == original:
            controls.append(("control: a reference banner is not rewritten", False, "could not inject the reference banner"))
        else:
            victim.write_text(injected, encoding="utf-8")
            plans = plan_banner(victim, 1151, work)
            refs = [p for p in plans if p["status"] == "reference"]
            changes = [p for p in plans if p["status"] == "change"]
            controls.append(
                (
                    "control: a reference banner is classified as a reference and not rewritten",
                    len(refs) == 1 and not changes,
                    f"{len(refs)} reference, {len(changes)} change",
                )
            )
            victim.write_text(original, encoding="utf-8")

        # control 4: files with no leading banner label are byte-identical afterwards
        mention_only = []
        for path in challenge_files(work / "challenges"):
            src = path.read_text(encoding="utf-8")
            if not ANY_ID_RE.search(src):
                continue
            if any(LEAD_RE.match(t) for _n, t in _print_literal_texts(ast.parse(src))):
                continue
            mention_only.append(path)
        before = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in mention_only}

        plans = plan_all(work, "banner")
        written, errors = apply_plans(work, plans, "banner")
        after = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in mention_only}
        controls.append(
            (
                f"control: {len(mention_only)} files without a banner label are unchanged ({written} files written)",
                before == after and not errors,
                "; ".join(errors[:2]),
            )
        )

        # control 5: after the apply the gate passes even with --strict-banner
        rc, out = _run_gate(work, strict_banner=True)
        controls.append(("control: gate passes with --strict-banner after the banner apply", rc == 0, _last_line(out, "LABEL-GATE")))

        # control 6: idempotent
        again = [p for p in plan_all(work, "banner") if p["status"] == "change"]
        controls.append(("control: a second banner plan is empty (idempotent)", not again, f"{len(again)} change(s)"))
    except RuntimeError:
        pass
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    failed = sum(1 for _l, ok, _d in controls if not ok)
    print("LABEL-FIX SELF-TEST")
    for label, ok, detail in controls:
        print(f"  [{'PASS' if ok else 'FAIL'}] {label}" + (f"  ({detail})" if detail else ""))
    print(f"SELF-TEST {'PASS' if not failed else 'FAIL'}: {len(controls) - failed}/{len(controls)} controls")
    return 0 if not failed else 1


# ---------------------------------------------------------------- main

def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="repository root (default: current directory)")
    ap.add_argument("--apply", action="store_true", help="write the changes (default: dry run)")
    ap.add_argument("--check", action="store_true", help="exit 1 if anything still disagrees; write nothing")
    ap.add_argument("--banners", action="store_true", help="fix the banner class instead of the docstring class")
    ap.add_argument("--all", action="store_true", help="fix both classes")
    ap.add_argument("--self-test", action="store_true", help="run the controls on a local clone")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--limit", type=int, default=0, help="show at most N planned changes (default 40)")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    if not (root / "challenges").is_dir():
        print(f"LABEL-FIX ERROR: {root / 'challenges'} not found", file=sys.stderr)
        return 2

    if args.self_test:
        return self_test(root)

    which = "all" if args.all else ("banner" if args.banners else "docstring")
    plans = plan_all(root, which)
    changed = [p for p in plans if p["status"] == "change"]
    refs = [p for p in plans if p["status"] == "reference"]
    unverified = [p for p in plans if p["status"] == "unverified"]
    nolabel = [p for p in plans if p["status"] == "nolabel"]
    skipped = [p for p in plans if p["status"] == "skip"]
    checked = len({p["script"] for p in plans})
    already = len(plans) - len(changed) - len(refs) - len(unverified) - len(nolabel) - len(skipped)

    written, errors = (0, [])
    if args.apply and not args.check:
        written, errors = apply_plans(root, plans, which)

    if args.json:
        print(
            json.dumps(
                {
                    "root": str(root),
                    "class": which,
                    "files_checked": checked,
                    "applied": bool(args.apply and not args.check),
                    "written": written,
                    "changes": len(changed),
                    "references": len(refs),
                    "unverified": len(unverified),
                    "unlabelled": len(nolabel),
                    "skipped": len(skipped),
                    "errors": errors,
                    "plan": [
                        {"script": p["script"], "line": p["line"], "from": p["from"], "to": p["to"]} for p in changed[:200]
                    ],
                },
                indent=2,
            )
        )
        if args.check:
            return 1 if changed or nolabel else 0
        return 1 if errors else 0

    mode = "APPLY" if (args.apply and not args.check) else ("CHECK" if args.check else "DRY RUN")
    print(f"LABEL FIX ({mode}) class={which}  root={root}")
    print(f"  files checked            {checked}")
    print(f"  already correct          {already}")
    print(f"  to rewrite               {len(changed)}")
    print(f"  cross-references skipped {len(refs)}")
    print(f"  unverified (no history)  {len(unverified)}")
    print(f"  carried no leading label {len(nolabel)}")
    print(f"  skipped                  {len(skipped)}")
    if args.apply and not args.check:
        print(f"  written                  {written}")
    for plan in nolabel[:10]:
        print(f"    unlabelled {plan['script']}:{plan['line']}  {plan.get('text', '')!r}")
    for plan in skipped[:10]:
        print(f"    skipped    {plan['script']}: {plan.get('reason', '')}")
    for plan in unverified[:10]:
        print(f"    unverified {plan['script']}:{plan['line']}  {plan['from']}  {plan.get('reason', '')}")
    for plan in refs[:10]:
        print(f"    reference  {plan['script']}:{plan['line']}  {plan['from']}  {plan.get('reason', '')}")
    for err in errors[:10]:
        print(f"    ERROR {err}")
    show = args.limit or 40
    if changed:
        print(f"  first {min(show, len(changed))} rewrites:")
        for plan in changed[:show]:
            print(f"    {plan['script']}:{plan['line']}  {plan['from']} -> {plan['to']}")
    if args.check:
        return 1 if changed or nolabel else 0
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
