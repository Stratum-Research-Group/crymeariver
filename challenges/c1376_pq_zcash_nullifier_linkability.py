#!/usr/bin/env python3
"""
C1376: PQ-Zcash Shielded Nullifier Cross-Pool Linkability Attack
================================================================
Models PQ-Zcash shielded transactions (`anthropics/crypto-notes` 000012):
if the nullifier PRF `nf = H(nk || rho)` omits `pool_id` domain separation,
spending a note in two different pools/epochs produces identical nullifiers,
linking shielded spends (`5/5`). Binding `pool_id` into `nf` isolates pools (`0/5`).

Primitive : pq zcash nullifier linkability
Technique : C1376: PQ-Zcash Shielded Nullifier Cross-Pool Linkability Attack
Target    : kind=model, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1376_pq_zcash_nullifier_linkability.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "model"


def nullifier(nk: bytes, rho: bytes, pool_id: bytes | None) -> bytes:
    msg = rho if pool_id is None else (pool_id + b"|" + rho)
    return hmac.new(nk, msg, hashlib.sha256).digest()


def main() -> dict[str, int]:
    rng = seeded_rng(11376)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        nk = rng.randbytes(32)
        rho = rng.randbytes(32)
        nf_a_vuln = nullifier(nk, rho, None)
        nf_b_vuln = nullifier(nk, rho, None)
        if hmac.compare_digest(nf_a_vuln, nf_b_vuln):
            recovered += 1

        nf_a_strict = nullifier(nk, rho, b"orchard-pq")
        nf_b_strict = nullifier(nk, rho, b"sapling-pq")
        if hmac.compare_digest(nf_a_strict, nf_b_strict):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1376 PQ-Zcash Nullifier Linkability: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
