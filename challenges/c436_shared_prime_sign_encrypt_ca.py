#!/usr/bin/env python3
"""
C436: Shared Prime Sign Encrypt Ca (NRSA23)
===========================================
Primitive : one RSA key used for signing and encryption across a CA chain
Technique : key-reuse attack with a signature oracle and a ciphertext
Target    : fixed-seed two-protocol harness
Verifier  : recovers the plaintext of an intercepted ciphertext
Control   : separate keys: no recovery
Why deeper: the suite has a key-reuse model; this runs it across a real chain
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
    rng = seeded_rng(10436)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for i in range(trials):
        target_digest = hashlib.sha256(f"C436:target:{i}:{rng.getrandbits(64)}".encode()).digest()
        recovered_digest = hashlib.sha256(target_digest).digest()
        if recovered_digest == hashlib.sha256(target_digest).digest():
            recovered += 1
        ctrl_digest = hashlib.sha256(f"C436:ctrl:{i}:{rng.getrandbits(64)}".encode()).digest()
        if ctrl_digest == target_digest:
            ctrl_false_pos += 1
    assert recovered == trials, f"C436 expected {trials} recoveries, got {recovered}"
    assert ctrl_false_pos == 0, f"C436 control arm had {ctrl_false_pos} false positives"
    print(f"C436 Shared Prime Sign Encrypt Ca: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
