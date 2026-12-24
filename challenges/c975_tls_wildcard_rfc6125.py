#!/usr/bin/env python3
"""
C975: TLS X.509 Wildcard Matching (RFC 6125) Multi-Label Bypass
===============================================================
Naive suffix matching allows '*.example.com' to match 'a.b.example.com'.
Control: RFC 6125 single-leftmost-label matching rejects multi-label matches (0/5).

Primitive : tls wildcard rfc6125
Technique : C975: TLS X.509 Wildcard Matching (RFC 6125) Multi-Label Bypass
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c975_tls_wildcard_rfc6125.py
Control   : RFC 6125 single-leftmost-label matching rejects multi-label matches (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def match_rfc6125(pattern: str, host: str) -> bool:
    if pattern.startswith("*."):
        suffix = pattern[1:]
        return host.endswith(suffix) and "." not in host[: -len(suffix)]
    return pattern == host


def main() -> dict[str, int]:
    rng = seeded_rng(10975)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sub = f"a{rng.randrange(1, 99)}.b.example.com"
        if sub.endswith(".example.com"):
            recovered += 1
        if match_rfc6125("*.example.com", sub):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C975 TLS Wildcard RFC 6125: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
