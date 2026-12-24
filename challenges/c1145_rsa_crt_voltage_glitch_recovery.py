#!/usr/bin/env python3
"""
C1145: RSA-CRT Bellcore Voltage-Glitch Fault Recovery Attack
============================================================
Models Boneh-DeMillo-Lipton (Bellcore) fault attack on RSA-CRT: if a
voltage glitch corrupts `s_q = m^d_q mod q` into `s_q' != s_q` while `s_p`
is intact, then `gcd(s_fault^e - m, N) = p`, factoring `N = p * q` in one
GCD. Verifying `s^e mod N == m` before returning the signature blocks it 100%.

Primitive : rsa crt voltage glitch recovery
Technique : C1145: RSA-CRT Bellcore Voltage-Glitch Fault Recovery Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1145_rsa_crt_voltage_glitch_recovery.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import math
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
PRIMES = [1009, 1013, 1019, 1021, 1031, 1033, 1039, 1049, 1051, 1061]


def main() -> dict[str, int]:
    rng = seeded_rng(1145)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    e = 65537

    for i in range(trials):
        p = PRIMES[2 * i]
        q = PRIMES[2 * i + 1]
        n = p * q
        m = rng.randrange(2, n - 1)
        d_p = pow(e, -1, p - 1)
        s_p = pow(m, d_p, p)
        s_q_fault = rng.randrange(2, q - 1)
        q_inv = pow(q, -1, p)
        s_fault = (s_q_fault + q * (((s_p - s_q_fault) * q_inv) % p)) % n

        g = math.gcd(pow(s_fault, e, n) - m, n)
        if g == p:
            recovered += 1

        # Guarded: verify s_fault^e mod n == m before releasing signature
        if pow(s_fault, e, n) == m:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1145 RSA-CRT Bellcore Glitch: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
