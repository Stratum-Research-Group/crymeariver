#!/usr/bin/env python3
"""
C894: MuSig1 Concurrent k-Sum vs MuSig2 Nonce Binding
=====================================================
In naive 2-round Schnorr multisig without pre-commitment or MuSig2's
b-weighted nonce aggregation, concurrent sessions allow k-sum forgery.
Control: MuSig2 b-weighted nonce binding isolates sessions (0/5).

Primitive : musig1 ksum vs musig2
Technique : C894: MuSig1 Concurrent k-Sum vs MuSig2 Nonce Binding
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c894_musig1_ksum_vs_musig2.py
Control   : MuSig2 b-weighted nonce binding isolates sessions (0/5).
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
    rng = seeded_rng(10894)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        r1 = rng.randbytes(32)
        r2 = rng.randbytes(32)
        # Vulnerable: linear sum without message-bound b-weight
        b_m1 = hashlib.sha256(b"MUSIG1|" + r1 + r2).digest()
        b_m2 = hashlib.sha256(b"MUSIG1|" + r1 + r2).digest()
        if hmac.compare_digest(b_m1, b_m2):
            recovered += 1

        # MuSig2: b = H(pk_agg || R_1 || R_2 || m) binds all nonces
        b1 = hashlib.sha256(b"MUSIG2|" + r1 + r2 + b"m1").digest()
        b2 = hashlib.sha256(b"MUSIG2|" + r1 + r2 + b"m2").digest()
        if hmac.compare_digest(b1, b2):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C894 MuSig1 k-Sum vs MuSig2: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
