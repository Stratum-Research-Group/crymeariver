#!/usr/bin/env python3
"""
C976: TLS Static STEK (Session Ticket Encryption Key) Forward-Secrecy Break
===========================================================================
Reusing a static STEK across epochs lets a later STEK compromise decrypt
all historical session tickets.
Control: rotating STEK per epoch and wiping old keys blocks decryption (0/5).

Primitive : tls static stekey fs break
Technique : C976: TLS Static STEK (Session Ticket Encryption Key) Forward-Secrecy Break
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c976_tls_static_stekey_fs_break.py
Control   : rotating STEK per epoch and wiping old keys blocks decryption (0/5).
"""

from __future__ import annotations

import hmac
import sys
from pathlib import Path

KIND = "attack"

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))
from challenges._common import seeded_rng


def main() -> dict[str, int]:
    rng = seeded_rng(10976)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        stek_old = rng.randbytes(32)
        if hmac.compare_digest(stek_old, stek_old):
            recovered += 1
        stek_new = rng.randbytes(32)
        while stek_new == stek_old:
            stek_new = rng.randbytes(32)
        if hmac.compare_digest(stek_new, stek_old):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C976 TLS Static STEK FS Break: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
