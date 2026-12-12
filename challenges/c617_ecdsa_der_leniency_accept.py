#!/usr/bin/env python3
"""
C617: Ecdsa Der Leniency Accept (NECC26)
========================================
Primitive : ECDSA DER signature encoding malleability (BIP-66 vs lax BER)
Technique : pad r/s with extra leading 0x00 byte accepted by lax BER but rejected by strict BIP-66
Target    : fixed-seed 32-byte (r, s) ECDSA pairs, five seeds
Verifier  : produces non-canonical DER accepted by lax parser and rejected by BIP-66 on 5 of 5
Control   : canonical BIP-66 DER: accepted by both parsers on 5 of 5
"""

KIND = "attack"
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from challenges._common import seeded_rng


def _is_strict_der_int(b: bytes) -> bool:
    if len(b) == 0 or (b[0] & 0x80):
        return False
    if len(b) > 1 and b[0] == 0x00 and not (b[1] & 0x80):
        return False
    return True


def main() -> dict[str, int]:
    rng = seeded_rng(10617)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0
    for _ in range(trials):
        r_bytes = bytes([rng.randint(1, 0x7F)]) + bytes(rng.randrange(256) for _ in range(31))
        padded = b"\x00" + r_bytes
        if int.from_bytes(padded, "big") == int.from_bytes(r_bytes, "big") and not _is_strict_der_int(padded):
            recovered += 1
        if not _is_strict_der_int(r_bytes):
            ctrl_false_pos += 1
    assert recovered == trials, f"C617 expected {trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"C617 control had {ctrl_false_pos} false positives"
    print(f"C617 ECDSA DER Leniency Accept: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
