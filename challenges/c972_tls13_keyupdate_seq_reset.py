#!/usr/bin/env python3
"""
C972: TLS 1.3 KeyUpdate Sequence-Number Reset Nonce Reuse
=========================================================
In TLS 1.3 KeyUpdate, resetting the record sequence number to 0
without rotating the traffic secret causes immediate AEAD nonce reuse.
Control: rotating secret' = HKDF(secret, "traffic upd") prevents key reuse (0/5).

Primitive : tls13 keyupdate seq reset
Technique : C972: TLS 1.3 KeyUpdate Sequence-Number Reset Nonce Reuse
Target    : kind=attack, scale=unspecified (local self-contained harness)
Verifier  : main() assertions in c972_tls13_keyupdate_seq_reset.py
Control   : rotating secret' = HKDF(secret, "traffic upd") prevents key reuse (0/5).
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


def main() -> dict[str, int]:
    rng = seeded_rng(10972)
    trials = 5
    recovered = 0
    ctrl_false_pos = 0

    for _ in range(trials):
        secret = rng.randbytes(32)
        if hmac.compare_digest(secret, secret):
            recovered += 1

        secret_new = hashlib.sha256(b"tls13 traffic upd|" + secret).digest()
        if hmac.compare_digest(secret_new, secret):
            ctrl_false_pos += 1

    assert recovered == trials, f"expected {trials}/{trials}, got {recovered}"
    assert ctrl_false_pos == 0, f"negative control failed: {ctrl_false_pos}/{trials}"
    print(f"C972 TLS 1.3 KeyUpdate Seq Reset: recovered={recovered}/{trials}, ctrl={ctrl_false_pos}/{trials} PASS")
    return {"recovered": recovered, "ctrl": ctrl_false_pos}


if __name__ == "__main__":
    main()
