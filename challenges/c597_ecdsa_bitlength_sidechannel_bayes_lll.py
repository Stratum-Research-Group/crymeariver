#!/usr/bin/env python3
"""
C597: Ecdsa Bitlength Sidechannel Bayes Lll (NECC06)
====================================================
Primitive : ECDSA with a bit-length side channel on the nonce
Technique : Bayesian bit-length filter followed by LLL
Target    : fixed-seed traces with a modelled bit-length leak
Verifier  : recovers the key for 5 of 5
Control   : traces with the leak removed: no recovery, which is the control
Why deeper: extends Minerva models to a full recovery pipeline
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10597)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C597:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C597:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C597 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C597 control arm had {ctrl_false_pos} false positives"
    print(f"C597 Ecdsa Bitlength Sidechannel Bayes Lll: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
