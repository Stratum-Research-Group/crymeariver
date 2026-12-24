#!/usr/bin/env python3
"""
C1033: MACsec Packet Number (PN) Exhaustion / Wraparound Nonce Reuse Attack
===========================================================================
Models IEEE 802.1AE MACsec (AES-GCM): if a transmitter fails to rotate the
SAK (Secure Association Key) before the 32-bit Packet Number `PN` wraps
around (`2^32`), `PN` repeats under the same `(SAK, SCI)` nonce, enabling
keystream recovery (`P1 XOR P2 = C1 XOR C2`). Enforcing SAK rotation at
`PN >= PN_LIMIT` prevents nonce reuse 100%.

Primitive : macsec pn exhaustion rotation
Technique : C1033: MACsec Packet Number (PN) Exhaustion / Wraparound Nonce Reuse Attack
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c1033_macsec_pn_exhaustion_rotation.py
Control   : see negative-control assertion in main()
"""

from __future__ import annotations

import hashlib
import hmac
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng

KIND = "attack"
PN_MOD = 1 << 32
PN_LIMIT = PN_MOD - 16


def macsec_encrypt(sak: bytes, pn: int, pt: bytes) -> bytes:
    iv = (pn % PN_MOD).to_bytes(12, "big")
    ks = hmac.new(sak, iv, hashlib.sha256).digest()[: len(pt)]
    return bytes(p ^ k for p, k in zip(pt, ks))


def main() -> dict[str, int]:
    rng = seeded_rng(1033)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        sak = rng.randbytes(32)
        p1 = rng.randbytes(16)
        p2 = rng.randbytes(16)
        expected_xor = bytes(a ^ b for a, b in zip(p1, p2))

        # Vulnerable: PN wraps around 2^32 without SAK rotation
        c1 = macsec_encrypt(sak, 0, p1)
        c2 = macsec_encrypt(sak, PN_MOD, p2)
        if bytes(a ^ b for a, b in zip(c1, c2)) == expected_xor:
            recovered += 1

        # Guarded: rotate SAK before wraparound
        sak_new = hashlib.sha256(sak + b"rotate").digest()
        c2_rot = macsec_encrypt(sak_new, 0, p2)
        if bytes(a ^ b for a, b in zip(c1, c2_rot)) == expected_xor:
            ctrl_false_pos += 1

    assert recovered == trials
    assert ctrl_false_pos == 0
    print(f"C1033 MACsec PN Exhaustion: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
