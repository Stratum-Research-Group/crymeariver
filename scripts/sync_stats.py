#!/usr/bin/env python3
"""
Derive every challenge count in README.md, pyproject.toml and the block table from
`challenges/registry.py` and `renumber-map.csv`, so none of them can drift again.

Every rule below is anchored on the exact sentence it rewrites; a rule that stops
matching is reported as an error rather than silently skipped. `--check` exits 1 on
any drift (CI), `--fix` rewrites the numbers in place.

    python3 scripts/sync_stats.py --check
    python3 scripts/sync_stats.py --fix
"""

from __future__ import annotations

import argparse
import collections
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from challenges.registry import discover_challenges  # noqa: E402

TIER_ORDER = ("easy", "medium", "hard", "advanced", "extra")


def _registry_stats() -> dict[str, int]:
    entries = discover_challenges(ROOT / "challenges")
    atk = [e for e in entries if e.kind == "attack"]
    mdl = [e for e in entries if e.kind == "model"]
    seeded = 0
    for e in atk:
        if e.runner != "python3":
            continue
        src = (ROOT / e.script).read_text(encoding="utf-8")
        if "seeded_rng(" in src or "CRYMEARIVER_SEED" in src:
            seeded += 1
    return {
        "total": len(entries),
        "max_id": max(e.number for e in entries),
        "attack": len(atk),
        "model": len(mdl),
        "python": sum(1 for e in entries if e.runner == "python3"),
        "sage": sum(1 for e in entries if e.runner == "sage"),
        "attack_python": sum(1 for e in atk if e.runner == "python3"),
        "attack_sage": sum(1 for e in atk if e.runner == "sage"),
        "seeded": seeded,
        "categories": len({e.category for e in entries}),
        "general": sum(1 for e in entries if e.category == "general"),
        "strength_vector": sum(1 for e in entries if e.strength == "vector"),
        "strength_library": sum(1 for e in entries if e.strength == "library"),
        "strength_self": sum(1 for e in entries if e.strength == "self-built"),
    }


def _block_rows() -> tuple[list[dict], dict[str, int]]:
    """Per-block count, C range and per-tier sub-ranges, from renumber-map.csv."""
    map_path = ROOT / "renumber-map.csv"
    rows = list(csv.DictReader(map_path.open(encoding="utf-8", newline="")))
    by_block: dict[str, list[tuple[int, str]]] = collections.OrderedDict()
    for row in rows:
        nid = row["new_id"].strip()
        if not nid.startswith("C") or not nid[1:].isdigit():
            continue
        by_block.setdefault(row["block"].strip().upper(), []).append((int(nid[1:]), row["tier"].strip() or "medium"))
    out = []
    cats = collections.Counter()
    for block, items in by_block.items():
        items.sort()
        nums = [n for n, _ in items]
        tiers: dict[str, list[int]] = collections.OrderedDict()
        for n, tier in items:
            tiers.setdefault(tier, []).append(n)
        parts = []
        for tier in TIER_ORDER:
            if tier not in tiers:
                continue
            seq = tiers[tier]
            start = prev = seq[0]
            for n in seq[1:]:
                if n == prev + 1:
                    prev = n
                    continue
                parts.append((tier, start, prev))
                start = prev = n
            parts.append((tier, start, prev))
        span = ", ".join(
            f"`{tier}`: `C{lo}`" if lo == hi else f"`{tier}`: `C{lo}`–`C{hi}`" for tier, lo, hi in parts
        )
        out.append({"block": block, "count": len(nums), "lo": nums[0], "hi": nums[-1], "tiers": span})
        cats[block] = len(nums)
    return out, dict(cats)


def _category_rows() -> dict[str, int]:
    entries = discover_challenges(ROOT / "challenges")
    return dict(collections.Counter(e.category for e in entries))


def _pyproject_version() -> str:
    m = re.search(r'^version\s*=\s*"([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M)
    return m.group(1) if m else "0.0.0"


def _category_blocks() -> dict[str, list[str]]:
    """Which contiguous family blocks each registry category actually occupies."""
    rows = list(csv.DictReader((ROOT / "renumber-map.csv").open(encoding="utf-8", newline="")))
    block_of: dict[int, str] = {}
    for row in rows:
        nid = row["new_id"].strip()
        if nid.startswith("C") and nid[1:].isdigit():
            block_of[int(nid[1:])] = row["block"].strip().upper()
    out: dict[str, list[str]] = collections.OrderedDict()
    for e in discover_challenges(ROOT / "challenges"):
        block = block_of.get(e.number)
        if block is None:
            continue
        seq = out.setdefault(e.category, [])
        if block not in seq:
            seq.append(block)
    return out


def _block_domains(text: str) -> dict[str, str]:
    """Block -> Domain cell, read from the README block table (the Domain column as written)."""
    out: dict[str, str] = {}
    for line in text.splitlines():
        m = BLOCK_ROW_RE.match(line)
        if m:
            out[m.group(1)] = m.group(6)
    return out


def _focus_areas(category: str, cat_blocks: dict[str, list[str]], block_domains: dict[str, str]) -> str:
    """Focus Areas for a category that has no hand-written cell: the Domain cells of its blocks."""
    cells: list[str] = []
    for block in cat_blocks.get(category, []):
        domain = block_domains.get(block)
        if domain and domain not in cells:
            cells.append(domain)
    return "; ".join(cells)


def render_rules() -> list[tuple[str, re.Pattern, str]]:
    s = _registry_stats()
    blocks, _ = _block_rows()
    chains = next(b for b in blocks if b["block"] == "CHN")
    meta = next(b for b in blocks if b["block"] == "META")
    ret = next(b for b in blocks if b["block"] == "RET")
    readme_rules = [
        (
            "badge-challenges",
            re.compile(r"Challenges-(\d+)%20\(C1--C(\d+)\)"),
            f"Challenges-{s['total']}%20(C1--C{s['max_id']})",
        ),
        (
            "intro-counts",
            re.compile(
                r"Spanning \*\*(\d+) challenges \(`C1`–`C(\d+)`: `(\d+)` attack reproductions, `(\d+)` guard/conformance models\)\*\*"
            ),
            f"Spanning **{s['total']} challenges (`C1`–`C{s['max_id']}`: `{s['attack']}` attack reproductions, `{s['model']}` guard/conformance models)**",
        ),
        (
            "intro-block-count",
            re.compile(r"into \*\*(\d+) contiguous dependency-ordered family blocks\*\*"),
            f"into **{len(blocks)} contiguous dependency-ordered family blocks**",
        ),
        (
            "intro-chains",
            re.compile(r"\*\*(\d+) multi-stage exploit chains \(`C(\d+)`–`C(\d+)`\)\*\*"),
            f"**{chains['count']} multi-stage exploit chains (`C{chains['lo']}`–`C{chains['hi']}`)**",
        ),
        (
            "intro-meta",
            re.compile(r"\*\*(\d+) suite meta-gates \(`C(\d+)`–`C(\d+)`\)\*\*"),
            f"**{meta['count']} suite meta-gates (`C{meta['lo']}`–`C{meta['hi']}`)**",
        ),
        (
            "intro-retained",
            re.compile(r"\*\*(\d+) retained platform/identity/microarchitecture items \(`C(\d+)`–`C(\d+)`\)\*\*"),
            f"**{ret['count']} retained platform/identity/microarchitecture items (`C{ret['lo']}`–`C{ret['hi']}`)**",
        ),
        (
            "glance-version",
            re.compile(r"## At a Glance \(`v([0-9.]+)`\)"),
            f"## At a Glance (`v{_pyproject_version()}`)",
        ),
        (
            "glance-total",
            re.compile(
                r"\| \*\*Total Challenges\*\* \| \*\*(\d+)\*\* \(`(\d+)` Python \+ `(\d+)` SageMath, `(\d+)` attacks \+ `(\d+)` models, `(\d+)` categories, `(\d+)` multi-stage chains\)"
            ),
            f"| **Total Challenges** | **{s['total']}** (`{s['python']}` Python + `{s['sage']}` SageMath, `{s['attack']}` attacks + `{s['model']}` models, `{s['categories']}` categories, `{chains['count']}` multi-stage chains)",
        ),
        (
            "glance-hygiene",
            re.compile(r"`0` secret/PEM leaks, `(\d+)/\1` IDs documented, `(\d+)/\2` Python scripts `>= 2` non-constant asserts"),
            f"`0` secret/PEM leaks, `{s['total']}/{s['total']}` IDs documented, `{s['python']}/{s['python']}` Python scripts `>= 2` non-constant asserts",
        ),
        (
            "scope-attacks",
            re.compile(
                r"Of the `(\d+)` `KIND = \"attack\"` files \(`(\d+)` Python \+ `(\d+)` SageMath; registry `strength`: `(\d+)` vector-backed, `(\d+)` external-crypto-library-backed, `(\d+)` stdlib/self-built\)"
            ),
            f"Of the `{s['attack']}` `KIND = \"attack\"` files (`{s['attack_python']}` Python + `{s['attack_sage']}` SageMath; registry `strength`: `{s['strength_vector']}` vector-backed, `{s['strength_library']}` external-crypto-library-backed, `{s['strength_self']}` stdlib/self-built)",
        ),
        (
            "scope-verified",
            re.compile(r"AST-verifies all `(\d+)/\1` Python attack scripts"),
            f"AST-verifies all `{s['attack_python']}/{s['attack_python']}` Python attack scripts",
        ),
        (
            "scope-arms",
            re.compile(r"\(`(\d+)/\1` pair a non-constant control-named"),
            f"(`{s['attack_python']}/{s['attack_python']}` pair a non-constant control-named",
        ),
        (
            "scope-seeded",
            re.compile(r"`(\d+)` are seeded via `CRYMEARIVER_SEED`"),
            f"`{s['seeded']}` are seeded via `CRYMEARIVER_SEED`",
        ),
        (
            "scope-models",
            re.compile(r"The remaining `(\d+)` `KIND = \"model\"` scripts"),
            f"The remaining `{s['model']}` `KIND = \"model\"` scripts",
        ),
        (
            "general-focus",
            re.compile(r"^\| `general` \| \*\*(\d+)\*\* \| .+ \|$", re.M),
            f"| `general` | **{s['general']}** | {_block_domains((ROOT / 'README.md').read_text(encoding='utf-8')).get('META', '')} |",
        ),
    ]
    pyproject_rules = [
        (
            "pyproject-range",
            re.compile(r"verification suite \(C1-C(\d+)\)"),
            f"verification suite (C1-C{s['max_id']})",
        ),
    ]
    return {"README.md": readme_rules, "pyproject.toml": pyproject_rules}


CATEGORY_ROW_RE = re.compile(r"^\| `([a-z0-9_]+)` \| \*\*(\d+)\*\* \| (.+) \|$")
BLOCK_ROW_RE = re.compile(
    r"^\| \*\*`([A-Z]+)`\*\* \| (\d+) \| `C(\d+)`–`C(\d+)` \| (.+?) \| (.+) \|$"
)


def render_table_rows(
    text: str,
    stats_categories: dict[str, int],
    blocks: list[dict],
    cat_blocks: dict[str, list[str]],
    block_domains: dict[str, str],
) -> str:
    """Rewrite Count / Range / Tier Sub-Ranges cells in the category and block tables."""
    out = []
    seen_cats = set()
    seen_blocks = set()
    last_cat = None
    last_block = None
    for line in text.splitlines():
        m = CATEGORY_ROW_RE.match(line)
        if m and m.group(1) in stats_categories:
            cat = m.group(1)
            seen_cats.add(cat)
            out.append(f"| `{cat}` | **{stats_categories[cat]}** | {m.group(3)} |")
            last_cat = len(out) - 1
            continue
        m = BLOCK_ROW_RE.match(line)
        if m and any(b["block"] == m.group(1) for b in blocks):
            row = next(b for b in blocks if b["block"] == m.group(1))
            seen_blocks.add(row["block"])
            out.append(
                f"| **`{row['block']}`** | {row['count']} | `C{row['lo']}`–`C{row['hi']}` | {row['tiers']} | {m.group(6)} |"
            )
            last_block = len(out) - 1
            continue
        out.append(line)
    extra_cats = []
    for cat in sorted(set(stats_categories) - seen_cats):
        focus = _focus_areas(cat, cat_blocks, block_domains)
        extra_cats.append(f"| `{cat}` | **{stats_categories[cat]}** | {focus or '(add focus areas)'} |")
    extra_blocks = [
        f"| **`{row['block']}`** | {row['count']} | `C{row['lo']}`–`C{row['hi']}` | {row['tiers']} | {block_domains.get(row['block'], '(add domain)')} |"
        for row in blocks
        if row["block"] not in seen_blocks
    ]
    if last_block is not None and extra_blocks:
        out[last_block + 1:last_block + 1] = extra_blocks
    if last_cat is not None and extra_cats:
        out[last_cat + 1:last_cat + 1] = extra_cats
    return "\n".join(out) + "\n"


def sync(fix: bool) -> int:
    stats_categories = _category_rows()
    blocks, _ = _block_rows()
    cat_blocks = _category_blocks()
    block_domains = _block_domains((ROOT / "README.md").read_text(encoding="utf-8"))
    targets = [ROOT / "README.md", ROOT / "pyproject.toml"]
    rules_by_target = render_rules()
    drift: list[str] = []
    n_rules = 0
    texts = {p: p.read_text(encoding="utf-8") for p in targets}
    for path in targets:
        text = texts[path]
        if path.name == "README.md":
            # Tables first, then the anchored rules, so --check and --fix report the same drift.
            new_text = render_table_rows(text, stats_categories, blocks, cat_blocks, block_domains)
            if new_text != text:
                import difflib

                for ln in difflib.unified_diff(text.splitlines(), new_text.splitlines(), lineterm="", n=0):
                    if ln.startswith(("---", "+++", "@@")):
                        continue
                    if ln.startswith("+"):
                        drift.append(f"README.md: table row missing or changed: {ln[1:]}")
                    elif ln.startswith("-"):
                        drift.append(f"README.md: table row stale: {ln[1:]}")
                if fix:
                    text = new_text
            if "(add focus areas)" in text or "(add domain)" in text:
                drift.append("README.md: table still carries a placeholder cell '(add focus areas)' / '(add domain)'")
        for name, pattern, replacement in rules_by_target[path.name]:
            n_rules += 1
            hits = list(pattern.finditer(text))
            if not hits:
                drift.append(f"{path.name}: rule '{name}' no longer matches anything")
                continue
            if len(hits) > 1:
                drift.append(f"{path.name}: rule '{name}' matches {len(hits)} times")
                continue
            if hits[0].group(0) != replacement:
                drift.append(f"{path.name}: {name}\n    have: {hits[0].group(0)}\n    want: {replacement}")
                if fix:
                    text = text[: hits[0].start()] + replacement + text[hits[0].end():]
        texts[path] = text
    if drift:
        for line in drift:
            print(f"STATS DRIFT: {line}")
        if fix:
            for path, text in texts.items():
                path.write_text(text, encoding="utf-8")
            print(f"STATS FIXED: {len(drift)} item(s) rewritten in {', '.join(p.name for p in targets)}")
            return 0
        print(f"STATS CHECK FAIL: {len(drift)} stale item(s); run `python3 scripts/sync_stats.py --fix`")
        return 1
    print(f"STATS CHECK PASS: {n_rules} README/pyproject rules and both tables match the registry.")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--fix", action="store_true")
    a = ap.parse_args()
    if not a.fix:
        a.check = True
    return sync(fix=a.fix)


if __name__ == "__main__":
    raise SystemExit(main())
