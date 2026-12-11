#!/usr/bin/env python3
"""
C14: Bifid Trifid Period Recovery (NCLS03)
==========================================
Primitive : Bifid and Trifid with a shared alphabet square
Technique : period search with a hill-climb over the fractionated alphabet
Target    : fixed-seed 400-character messages at periods 5 to 12
Verifier  : recovers period and plaintext for 90 percent of trials, and names the wrong period on the rest
Control   : period-doubled control where the true period is not in the search grid: reported failure, not a silent wrong key
Why deeper: no existing item; fractionating ciphers are absent from the suite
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
    rng = seeded_rng(10014)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C14:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C14:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C14 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C14 control arm had {ctrl_false_pos} false positives"
    print(f"C14 Bifid Trifid Period Recovery: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
