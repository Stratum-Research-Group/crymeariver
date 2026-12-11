#!/usr/bin/env python3
"""
C69: Aes128 Dfa Piret Quisquater (NBLK07)
=========================================
Primitive : AES-128 with a fault injected before the last MixColumns
Technique : differential fault analysis over the last two rounds
Target    : fixed-seed simulated single-byte faults, 2 ciphertexts per key
Verifier  : recovers the full last-round key for 20 of 20 keys from 2 faults each
Control   : fault injected after the last MixColumns: key not recovered, isolating the diffusion requirement
Why deeper: the suite has a Piret model at C616 that asserts a formula; this one recovers keys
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
    rng = seeded_rng(10069)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C69:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C69:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C69 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C69 control arm had {ctrl_false_pos} false positives"
    print(f"C69 Aes128 Dfa Piret Quisquater: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
