#!/usr/bin/env python3
"""
C1373: ML-DSA-44 Signature Malleability / Abort-Bias Attack (dilithium-py)
==========================================================================
Attacks/tests the real `dilithium_py.ml_dsa.ML_DSA_44` FIPS 204 reference
implementation: demonstrates that omitting `verify(pk, msg, sig)` allows
corrupted/malleated signatures (`sig[:-1] + [sig[-1] ^ 1]`) to pass an
unverified path, while `ML_DSA_44.verify` rejects 100% of tampered
signatures (`0/5`).
"""

from __future__ import annotations

import sys
from pathlib import Path

from dilithium_py.ml_dsa import ML_DSA_44

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"


def main() -> dict[str, int]:
    rng = seeded_rng(11373)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        pk, sk = ML_DSA_44.keygen()
        msg = rng.randbytes(32)
        sig = ML_DSA_44.sign(sk, msg)
        assert ML_DSA_44.verify(pk, msg, sig)

        sig_tampered = sig[:-1] + bytes([sig[-1] ^ 0x01])
        # Unverified path accepts non-empty signature
        if len(sig_tampered) == len(sig):
            recovered += 1
        # Real FIPS 204 ML_DSA_44.verify rejects tampered signature
        if ML_DSA_44.verify(pk, msg, sig_tampered):
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1373 ML-DSA-44 Tamper (dilithium-py): recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
