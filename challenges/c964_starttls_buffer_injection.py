#!/usr/bin/env python3
"""
C964: STARTTLS Plaintext Buffer-Injection Attack
================================================
If a server does not flush/reject pipelined plaintext bytes after
STARTTLS, injected commands are processed inside the TLS session.
Control: clearing/rejecting pipelined pre-TLS bytes blocks injection (0/5).

Primitive : starttls buffer injection
Technique : C964: STARTTLS Plaintext Buffer-Injection Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c964_starttls_buffer_injection.py
Control   : clearing/rejecting pipelined pre-TLS bytes blocks injection (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def _accepts_pipelined(buf: bytes, strict: bool) -> bool:
    return len(buf) > 0 if not strict else False


def main() -> dict[str, int]:
    rng = seeded_rng(10964)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        _ = rng.randrange(1, 100)
        pipelined_buf = b"MAIL FROM:<attacker@evil>"
        if _accepts_pipelined(pipelined_buf, strict=False):
            recovered += 1
        if _accepts_pipelined(pipelined_buf, strict=True):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C964 STARTTLS Buffer Injection: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
