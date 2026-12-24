#!/usr/bin/env python3
"""Measure exact and near-duplicate challenge bodies in challenges/c*.py.

Methodology item #28: publish effective distinct count beside raw count.
"""

from __future__ import annotations

import glob
import hashlib
import re
import sys

TOKEN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*|[0-9]+|[^\s]")


def _normalize(src: str) -> list[str]:
    lines = []
    for line in src.splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        lines.append(s)
    return TOKEN_RE.findall("\n".join(lines))


def _shingles(tokens: list[str], k: int = 8) -> set[tuple[str, ...]]:
    if len(tokens) < k:
        return {tuple(tokens)} if tokens else set()
    return {tuple(tokens[i : i + k]) for i in range(len(tokens) - k + 1)}


def main() -> int:
    files = sorted(glob.glob("challenges/c*.py"))
    by_hash: dict[str, list[str]] = {}
    shingle_map: dict[str, set[tuple[str, ...]]] = {}

    for path in files:
        with open(path, encoding="utf-8") as fh:
            src = fh.read()
        toks = _normalize(src)
        digest = hashlib.sha256(" ".join(toks).encode("utf-8")).hexdigest()
        by_hash.setdefault(digest, []).append(path)
        shingle_map[path] = _shingles(toks)

    exact_groups = [g for g in by_hash.values() if len(g) > 1]
    exact_dup_files = sum(len(g) - 1 for g in exact_groups)
    effective_exact = len(files) - exact_dup_files

    print(f"raw_count={len(files)}")
    print(f"exact_dup_groups={len(exact_groups)}")
    print(f"exact_dup_files={exact_dup_files}")
    print(f"effective_distinct_exact={effective_exact}")
    for g in exact_groups[:10]:
        print("EXACT:", ", ".join(g))
    if len(exact_groups) > 10:
        print(f"... ({len(exact_groups) - 10} more exact-duplicate group(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
