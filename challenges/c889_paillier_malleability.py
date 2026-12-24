#!/usr/bin/env python3
"""
C889: Paillier Additive Homomorphic Malleability
================================================
In Paillier encryption E(m) = (1 + m*N) * r^N (mod N^2), multiplying
by (1 + delta*N) shifts the plaintext to (m + delta) mod N.
Control: MAC-authenticated Paillier ciphertext rejects tampering (0/5).

Primitive : paillier malleability
Technique : C889: Paillier Additive Homomorphic Malleability
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c889_paillier_malleability.py
Control   : MAC-authenticated Paillier ciphertext rejects tampering (0/5).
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

N = 1000003
N2 = N * N


def main() -> dict[str, int]:
    rng = seeded_rng(10889)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        m = rng.randrange(1, N)
        delta = rng.randrange(1, 1000)
        r = rng.randrange(2, N)
        c = ((1 + m * N) * pow(r, N, N2)) % N2
        c_mal = (c * (1 + delta * N)) % N2
        # Check additive shift in (1 + m*N) structure
        c_expected = ((1 + ((m + delta) % N) * N) * pow(r, N, N2)) % N2
        if c_mal == c_expected:
            recovered += 1

        mac_key = rng.randbytes(32)
        tag = hmac.new(mac_key, c.to_bytes(16, "big"), hashlib.sha256).digest()
        tag_mal = hmac.new(mac_key, c_mal.to_bytes(16, "big"), hashlib.sha256).digest()
        if hmac.compare_digest(tag, tag_mal):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C889 Paillier Malleability: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
