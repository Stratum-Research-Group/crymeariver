#!/usr/bin/env python3
"""
C852: PLONK Fiat-Shamir Last-Challenge Omission (Frozen Heart)
==============================================================
Omitting commitment R and public key pk from the Fiat-Shamir challenge
c = H(msg) lets an attacker choose z and c first and solve for R = g^z * pk^{-c}.
Control: binding c = H(dom || pk || R || msg) rejects forgery (0/5).

Primitive : plonk fiat shamir last challenge
Technique : C852: PLONK Fiat-Shamir Last-Challenge Omission (Frozen Heart)
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c852_plonk_fiat_shamir_last_challenge.py
Control   : binding c = H(dom || pk || R || msg) rejects forgery (0/5).
"""

from __future__ import annotations

import hashlib
import sys
from pathlib import Path

KIND = "attack"
SCALE = "toy"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

Q = 1000000289
P = 2 * Q + 1
G = 4


def h_vuln(msg: bytes) -> int:
    return (int.from_bytes(hashlib.sha256(msg).digest(), "big") % (Q - 1)) + 1


def h_strict(pk: int, r_pt: int, msg: bytes) -> int:
    data = f"PLONK-FS|{pk}|{r_pt}|".encode() + msg
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def main() -> dict[str, int]:
    rng = seeded_rng(10852)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q)
        pk = pow(G, sk, P)
        msg = f"plonk-msg-{rng.randrange(1, 100000)}".encode()

        c_vuln = h_vuln(msg)
        z_forged = rng.randrange(2, Q)
        r_forged = (pow(G, z_forged, P) * pow(pk, (-c_vuln) % Q, P)) % P

        if pow(G, z_forged, P) == (r_forged * pow(pk, c_vuln, P)) % P:
            recovered += 1

        c_strict = h_strict(pk, r_forged, msg)
        if pow(G, z_forged, P) == (r_forged * pow(pk, c_strict, P)) % P:
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C852 PLONK FS Last Challenge: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
