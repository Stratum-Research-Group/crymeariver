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

    # Fast MinHash-less inverted-index candidate pruning for Jaccard >= 0.85
    # Only compare pairs sharing rare shingles (df <= 5).
    threshold = 0.85
    inv: dict[tuple[str, ...], list[str]] = {}
    for path, sh in shingle_map.items():
        for s in sh:
            inv.setdefault(s, []).append(path)

    candidate_pairs: dict[tuple[str, str], int] = {}
    for paths in inv.values():
        if 2 <= len(paths) <= 5:
            for i in range(len(paths)):
                for j in range(i + 1, len(paths)):
                    pair = (paths[i], paths[j])
                    candidate_pairs[pair] = candidate_pairs.get(pair, 0) + 1

    near_pairs: list[tuple[float, str, str]] = []
    for (p1, p2), shared in candidate_pairs.items():
        if shared < 10:
            continue
        s1, s2 = shingle_map[p1], shingle_map[p2]
        inter = len(s1 & s2)
        union = len(s1 | s2)
        if union and (inter / union) >= threshold:
            near_pairs.append((inter / union, p1, p2))

    near_pairs.sort(reverse=True)
    # Union-find to estimate effective distinct count at threshold=0.85
    parent = {p: p for p in files}

    def find(x: str) -> str:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for _, p1, p2 in near_pairs:
        r1, r2 = find(p1), find(p2)
        if r1 != r2:
            parent[r2] = r1

    distinct_near = len({find(p) for p in files})
    print(f"near_dup_threshold={threshold}")
    print(f"near_dup_pairs={len(near_pairs)}")
    print(f"effective_distinct_near={distinct_near}")
    for sim, p1, p2 in near_pairs[:10]:
        print(f"NEAR ({sim:.3f}): {p1} <-> {p2}")
    if len(near_pairs) > 10:
        print(f"... ({len(near_pairs) - 10} more near-duplicate pair(s))")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
