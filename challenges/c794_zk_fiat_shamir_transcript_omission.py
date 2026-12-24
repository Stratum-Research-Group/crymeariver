#!/usr/bin/env python3
"""
C794: ZK Fiat-Shamir Transcript Omission (Frozen Heart)
=======================================================
Omitting the commitment R (and public key pk) from the Fiat-Shamir
challenge hash c = H(msg) lets an attacker pick z and c first and
solve for R = g^z * pk^{-c}, forging a proof without witness sk.
Control: binding c = H(dom || pk || R || msg) rejects forgery (0/5).

Primitive : zk fiat shamir transcript omission
Technique : C794: ZK Fiat-Shamir Transcript Omission (Frozen Heart)
Target    : kind=attack, scale=toy (local self-contained harness)
Verifier  : main() assertions in c794_zk_fiat_shamir_transcript_omission.py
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
    data = f"FS-STRICT|{pk}|{r_pt}|".encode() + msg
    return (int.from_bytes(hashlib.sha256(data).digest(), "big") % (Q - 1)) + 1


def main() -> dict[str, int]:
    rng = seeded_rng(10794)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sk = rng.randrange(2, Q)
        pk = pow(G, sk, P)
        msg = f"fs-msg-{rng.randrange(1, 100000)}".encode()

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
    print(f"C794 ZK Fiat-Shamir Omission: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
