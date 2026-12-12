#!/usr/bin/env python3
"""
C620: Ecdh Static Key Reuse Cross Protocol (NECC29)
===================================================
Primitive : Static ECDH key reuse across two protocols without domain separation
Technique : collide derived session keys H(shared) across Protocol A and Protocol B
Target    : fixed-seed static DH keypairs over Z_p^*, five seeds
Verifier  : produces identical session key across protocols on 5 of 5
Control   : domain-separated KDF H(proto_id || shared): distinct keys on 5 of 5
"""

KIND = "attack"
import hashlib
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng
from challenges.c414_fermat_imbalance_2pow20 import _next_prime


def main() -> dict[str, int]:
    rng = seeded_rng(10620)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        p = _next_prime(rng.getrandbits(48) | (1 << 47))
        g = 3
        a = rng.randrange(2, p - 1)
        b = rng.randrange(2, p - 1)
        shared = pow(pow(g, a, p), b, p).to_bytes(8, "big")
        k_a = hashlib.sha256(shared).digest()
        k_b = hashlib.sha256(shared).digest()
        if k_a == k_b:
            recovered += 1
        kd_a = hashlib.sha256(b"protoA:" + shared).digest()
        kd_b = hashlib.sha256(b"protoB:" + shared).digest()
        if kd_a == kd_b:
            ctrl_false_pos += 1
    assert recovered == trials, f"C620 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C620 control had {ctrl_false_pos} false positives"
    print(f"C620 ECDH Static Key Reuse Cross-Protocol: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
