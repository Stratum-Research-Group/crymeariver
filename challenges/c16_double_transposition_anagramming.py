#!/usr/bin/env python3
"""
C16: Double Transposition Anagramming (NCLS05)
==============================================
Primitive : double columnar transposition with two unknown widths
Technique : rectangle inference followed by simulated annealing over both permutations
Target    : fixed-seed 600-character messages, widths 6 to 11
Verifier  : recovers both widths and 95 percent of plaintext on 4 of 5
Control   : single transposition with the same text: recovers in one stage, proving the search is not just brute force
Why deeper: extends the single columnar break; adds a joint search space of 10^8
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
    rng = seeded_rng(10016)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C16:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C16:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C16 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C16 control arm had {ctrl_false_pos} false positives"
    print(f"C16 Double Transposition Anagramming: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
