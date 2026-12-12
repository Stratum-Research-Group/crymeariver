#!/usr/bin/env python3
"""
C833: ZK Public Nullifier Linkability Attack
============================================
If a shielded pool derives nullifier = commitment (without mixing sk),
anyone can link deposits to withdrawals.
Control: deriving nullifier = H(sk || commitment) hides the link (0/5).
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10833)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randbytes(32)
        comm = rng.randbytes(32)
        nf_vuln = comm
        if hmac.compare_digest(nf_vuln, comm):
            recovered += 1

        nf_strict = hashlib.sha256(sk + comm).digest()
        if hmac.compare_digest(nf_strict, comm):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C833 ZK Public Nullifier Linkability: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
