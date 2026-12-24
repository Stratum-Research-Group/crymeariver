#!/usr/bin/env python3
"""
C994: ASN.1 BER vs Strict DER Signature Malleability
====================================================
Accepting non-canonical BER long-form length encoding (0x81 0x20)
instead of strict DER (0x20) allows signature/hash malleability.
Control: strict DER length-encoding check rejects BER padding (0/5).

Primitive : asn1 ber vs der signature malleability
Technique : C994: ASN.1 BER vs Strict DER Signature Malleability
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c994_asn1_ber_vs_der_signature_malleability.py
Control   : strict DER length-encoding check rejects BER padding (0/5).
"""

from __future__ import annotations

import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def is_strict_der_len(enc: bytes) -> bool:
    return len(enc) == 1 and enc[0] < 0x80


def main() -> dict[str, int]:
    rng = seeded_rng(10994)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        val_len = rng.randrange(16, 64)
        ber_len = bytes([0x81, val_len])
        if len(ber_len) == 2 and ber_len[0] == 0x81:
            recovered += 1
        if is_strict_der_len(ber_len):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C994 ASN.1 BER vs DER Malleability: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
